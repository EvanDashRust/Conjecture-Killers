# Pass 218 — High-degree exterior contacts and an odd-phase restoration test

**Status:** Erdős #64 remains open. This pass is a written strengthening of the stable-expander exterior-return calculation and a conditional damage bound without a maximum-degree hypothesis. No Lean certification or unrestricted resolution is asserted.

Principal input: [Mabel's bare-core handoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/a7139de2f050cbebe04a7318b8efca5084770f76/Research/Erdos64/work/astra63/BareHandoff.md). Use the actual stable graph E, central block B, simple 3-connected skeleton T, modulus H, phase function phi, and parameters R,n of [stable_expander.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/a7139de2f050cbebe04a7318b8efca5084770f76/Research/Erdos64/work/astra63/stable_expander.md) and [outside_residues.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/a7139de2f050cbebe04a7318b8efca5084770f76/Research/Erdos64/work/astra63/outside_residues.md). In the bare-core applications also retain the original geometric hypotheses and sparse cut of [stretched_branches.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/a7139de2f050cbebe04a7318b8efca5084770f76/Research/Erdos64/work/astra63/stretched_branches.md), [odd_slot.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/a7139de2f050cbebe04a7318b8efca5084770f76/Research/Erdos64/work/astra63/odd_slot.md) and [odd_core_order.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/a7139de2f050cbebe04a7318b8efca5084770f76/Research/Erdos64/work/astra63/odd_core_order.md). To avoid confusing the skeleton with the packing sites, call the former L in this note.

## 1. Two forbidden links: no matching is necessary

For **every** fixed edge e of L, at most O(R^8) other edges f have L-e-f not 2-connected. In particular we need not assume the selected edges form a matching, and this estimate is independent of maximum degree.

L is 3-connected, hence removing two edges cannot disconnect it. If deleting a vertex v after removing e,f disconnects it, take a smallest component S of L-e-f-v. It has at most half of L. Both e and f cross from S to the remaining vertices other than v: L-v is 2-connected and remains connected after one edge loss. The original outside vertex boundary of S belongs to v and the two other ends of e,f, so has size at most three. Expansion of L gives |S|=O(R^2). The set S is connected in L and contains an endpoint of e.

For completeness, enumerate connected sets of size at most C R^2, with at most three exterior neighbors and a specified seed. Maintain an included set and an ordered frontier of unclassified neighbors. Decide inclusion or permanent exclusion of the first unclassified neighbor; a connected target is reconstructed uniquely by the positions of the at most three exclusions in at most C R^2+3 decisions. The number of possibilities is O(R^6); there are two seeds for e. For each such S, the number of possible f **crossing** the cut is at most 3|S|=O(R^2), since L is simple. Unlike counting all links incident with S, this uses no degree bound and no matching property. This proves the claim.

If two slots corresponding to e,f are forbidden in their entirety (open interiors and hanging components at interior sites), their union has O(R^2) vertices. After one further site loss, L-e-f still has all surviving anchors connected using the remaining slots: the loss disables at most one additional link or one anchor. There are more than R^490 anchors, whereas a nonmajority component in E after O(R^2) losses has O(R^4) vertices by expansion. Thus the stable theorem's endpoint test holds for any distinct surviving anchors at the selected slots. This includes adjacent selected links.

## 2. Three actual returns through one outside site

Take distinct selected links, each with an oriented passage P from x to y of length w, an open position i on P counted from x, and a path of length a from that position to one fixed site z outside E. This last path stays in the slot until its last edge, avoids P except at its initial site, and has no anchors. The slot includes hanging components at its internal sites. Choose at most one record on each link. Within a class insist on equal (phi(x),phi(y),w,i,a); there are O(R^6) possible records since the slot sizes and all lengths are O(R^2).

Write Q for the set of residues modulo H of dyadic lengths p in the common interval [2R^40,n/R^14]. It is nonempty for the stated parameters. Each exterior return below costs O(R^2), so this interval suffices for p minus that return to be in [R^40,n/R^14]. The two slots can be entirely forbidden for the new stable inside route. Whenever we choose the pair to satisfy section 1, the endpoint test is satisfied.

There are three precise ways to concatenate:

* opposite portions on two different records, of total price w+2a, corrected residue 2a modulo H, since w+phi(x)+phi(y)=0;
* two x-prefixes, of price 2(i+a), corrected residue 2(i+a), since 2phi(x)=0;
* two y-suffixes, of price 2(w-i+a), corrected residue 2(w-i+a).

Each is a genuinely simple exterior path if its two anchor endpoints are different. Open slots are private, and the only common outside site is z. The opposite portions can always be chosen with distinct endpoints: if x on the first equals y on the second, reverse the roles; both equalities would make the two links the same unordered pair.

Consequently in a dyadic-free host, the entire record class has O(R^8) links if either 2a belongs to Q or **both** 2(i+a) and 2(w-i+a) belong to Q. In the latter case at least one of the two same-role pairs has distinct endpoints, again because the links are distinct.

If just the prefix residue belongs to Q, there are O(R^8) distinct x anchors (one record per distinct x and section 1); analogously for suffixes. If the compatible prefix price i+a itself is a power of two, at most one record can use any given x, since two copies at that anchor make the actual dyadic cycle 2(i+a), without the stable inside theorem. Hence the same O(R^8) all-link bound applies in this case also. The analogous suffix statement holds. These tests retain the 2-adic and period conditions; membership in the odd-part power subgroup alone is insufficient.

In particular high-degree stars of contaminated links no longer evade the cross-return test by having only a small matching. The proof makes no assumption about how many links meet one anchor.

## 3. The prime-residue specialization

Assume H=q or 2q, where q is an odd prime, and the dyadic exponents in the common interval cover a full multiplicative period of 2 modulo q, with 2 a primitive root modulo q. Then a corrected price 2u belongs to Q exactly when q does not divide u. This holds in particular for H=3 or 6 once R is sufficiently large. Every passage has q dividing w.

For any record with q not dividing a the opposite-port test applies. If q divides a but does not divide i, **both** same-role tests apply. Thus for each fixed outside site z, the number of skeleton slots admitting even one such nonneutral record is O(R^14), after multiplying the O(R^8) bound by the O(R^6) possible records. All records in all other slots satisfy

    a = i = 0 (mod q).

This assertion concerns every such choice of passage and arm in a nonexceptional slot, not merely a chosen shortest route. To prove the simultaneous assertion, first choose one violating record per slot for z, then count. For a set Y of outside sites, the number of exceptional slots is at most O(|Y|R^14). In particular direct edges to Y from an open slot position are exceptional (a=1). Attachments at the anchors themselves are not included in the estimate and need not be.

For general H the exact three tests in section 2 remain available. A prime odd factor alone is not enough for the displayed two-zero phase condition when H has a larger two-part or when the dyadic interval does not cover the required residues.

## 4. Count damage only at open slot sites

Here work in the original bare-core geometry. Let d be the number of sites of J losing original bare incidences in J, and Y=J-E the vertices deleted by stability. Write D_open for the number of internal sites of represented links of L having some original bare incidence missing *in that link*, and do not count any anchor. Then

    |B| = O(D_open).

Indeed a link with zero such internal sites is an original clean two-terminal network with odd congruence, hence a path of length at most 17. A link with d_e>0 internal damaged sites has order O(1+d_e) by the odd-core order theorem. The number of exceptional links is at most D_open. Delete only those links from the logical skeleton; each surviving link is now an original bivalent odd subdivision. The number of sites of logical degree at most two is at most twice the number of removed links because L originally has degree at least three everywhere. The odd subdivision theorem bounds the entire remaining skeleton order by 62 D_open, without any degree cap. The same theorem applied to the induced logical subgraphs shows 2-degeneracy, so there are at most twice that many retained links. Summing the physical link orders proves the claim. It is important that the untested anchor stars are irrelevant: they carry no internal incidence requirement.

Every internal site counted in D_open is either damaged in J, adjacent to Y, or the joint of one or more components hanging off B in E. In the specialization of section 3, all direct Y edges in slot interiors and all hanger joints admitting a nonzero-phase record occur in O(|Y|R^14) exceptional slots. They account for O(|Y|R^16) internal sites, since each slot has O(R^2) order. Let h_bad be the number of remaining distinct open slot joints carrying hangers. Such joints have no nonneutral record in the scope of section 3. Then

    |B| = O(d + |Y|R^16 + h_bad).

The stable block centroid argument bounds the total volume hanging at one joint by O(R^2). Hence n <= |Y| + O(R^2)|B|. This gives a damage-or-refractory-hanging-joint dichotomy without a degree bound, under the prime-residue hypothesis. In particular if all hangers are at anchors, or all but negligible open joints furnish a qualifying nonneutral record, their potentially enormous degrees do not invalidate this estimate. This is not by itself the linear-in-n damage theorem.

## 5. Restore the neutral arms in a genuine subdivision

The following is a stronger consequence for a restricted but physically meaningful high-degree model. Retain the prime-residue assumption and suppose B is a genuine subdivision of L (each slot inside B is a single path, not a general parallel/rigid expansion). At every internal joint of a B link, assume every component hanging off B in E is a path from its joint with exactly one edge to Y, at its far end, and no other edge to Y. Thus it gives a private joint-to-Y arm. Direct edges from these joints to Y are allowed as one-edge arms. No restrictions on hanging components at anchors or on edges inside Y. Losses of original bare incidences in J are accounted for by d as above. The total size of each slot (including its hangers) is O(R^2) from stability.

Remove the t=O(|Y|R^14) exceptional slots of section 3, including the arms at their open sites. Keep the original anchors even when a link was removed. Split every remaining B passage at every open site having an arm, promoting these joints to logical vertices. Every split segment has length a positive multiple of q, because the original passage length and every promoted position are divisible by q. Every arm there is also a positive multiple of q. Include its endpoint in Y as a logical vertex. Ignore the arms and hanging components at original anchors; their internal stars are not being tested.

Now discard any split segment or arm with an interior site damaged in J. At most d such links are discarded, since their open interiors are private. The surviving links have only original bivalents in their open interiors: in B this follows from being a nonpromoted site with no extra incidence in J; off B it follows from the private hanger-path hypothesis. Damaged endpoints need not be removed. There cannot be two surviving arms from the same promoted site to the same y: their union is an actual two-terminal network with all original interior stars and all passage prices divisible by q. The odd-slot theorem would make this network a path. The logical graph K of retained segments and arms is therefore simple, with all edge lengths multiples of q; other potential parallelisms are excluded by simplicity of L and the split construction.

Every original anchor starts with degree at least three in L, and each promoted joint initially has its two segments and at least one arm. The only low-degree vertices in K are among endpoints of the t removed original links, endpoints of discarded damaged segments or arms, and Y. The number of low sites is at most 2t+2d+|Y|. The odd-subdivision theorem now gives

    |K| <= 31(2t+2d+|Y|),       |E(K)| <= 2|K|.

This does not assume the new Y sites have high degree; they are explicitly charged. It also allows arbitrarily high degrees at them. Every original L link not removed as exceptional has at least one surviving segment, unless it contains a discarded damaged segment. Hence |E(L)| <= t+d+|E(K)|. Using the stable volume estimate n <= |Y|+20R^2(|L|+|E(L)|) (enlarge the absolute constant if needed), we obtain

    n = O(R^2(d + |Y|R^14)).

Because |Y| <= R^325 and n >= R^1000, the second term is negligible, so d >= c n/R^2. In particular the earlier maximum-degree obstruction has been removed for this genuine-subdivision and private-path-hanger case, even though the deleted vertices may have unbounded degrees and their neutral attachments can be numerous. Restoring the neutral arms, instead of charging every adjacent site as a defect, is essential.

## 6. Scope and reproducibility

The finite JavaScript controls enumerate every labelled 3-connected graph on four through six vertices and check the crossing property for every relevant edge-pair and vertex deletion; they also verify the three-residue classification for ten sample primitive-root primes with H=q and H=2q. These controls do not prove expansion or the stable theorem, and do not test the original geometric comparison hypotheses at unbounded orders. Run `node ExteriorContacts218.js`; the exact receipt is `ExteriorContacts218Results.json`.

The general obstruction is now specifically the refractory case inside nonpath slots, multiply-attached hanging components, and moduli where the three-return test leaves nonzero phases. The pure-path restoration does not allow replacing a branching or multiply-attached hanger by a single arm, nor does the two-zero conclusion hold for arbitrary H. The general bare localization statement and unrestricted #64 remain unproved.
