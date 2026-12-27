# Pass 310 — Three-contact exchanges, exact return components, and local caps on expensive W

27 December 2026 UTC. **Written structural reduction, conditional when transferred to the marked growing problem.** The maximum-count skeleton statements in Sections 1–3 are finite graph lemmas; they do not require the dyadic exclusion. Sections 4–5 require the physical common-fold and comparison inputs of the one-ended untagged strip. The unrestricted vertex ceiling is still open. This pass targets the arbitrary *unused* varying children that remain in the modulus-four overhead exception from [Pass 309](Pass-309.md), not a new lower-order census.

## 1. The exact intervals on a maximum-count path

Use the rigid-node setting of [ratio route](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/ratio_route.md). In an abstract finite simple 3-connected capped skeleton J, remove its virtual parent edge st. Give every other edge a nonnegative integer weight, namely the count m of minimal varying descendants of that link. An exact link has weight zero, a varying link positive. Each edge represents a private physical two-terminal piece. Let P be a simple s,t skeleton path of maximum total weight. In this section and Section 2, this is the sole optimization. For the physical length assertion in Section 3, choose a shortest expanded path among the maximum-count choices. Exact links have a fixed through length; varying links can use their already fixed maximum-count traversals. Private interiors allow independent substitutions.

Delete the k positive edges of P, leaving ordered vertex-disjoint intervals I_0,...,I_k. An interval can be a singleton. Every edge along an interval is exact, and every edge of P separating intervals is retained throughout each exchange below. An **excursion** between distinct P vertices is a simple path with all internal vertices outside P, not using st. Its weight is the sum of its link weights.

* No positive excursion has both ends in one interval. Replacing the segment between its ends retains all selected positive links and gains positive weight.
* Between two particular intervals, two internally disjoint excursions with distinct ends, at least one positive, cannot have their ends in the **same** order on the two intervals. Indeed if the four ordered sites on P are a,b,c,d, with excursions a–c and b–d, follow P to a, the first excursion to c, P backwards to b, the second excursion to d, and P forward to t. The discarded portions a–b and c–d have weight zero. Every selected positive edge of P is kept, in one direction or the other. This is a physical simple path after expansion. The case of shared endpoints is not covered by this statement.
* For later length use, a zero excursion between two sites of one exact interval cannot have a smaller achievable physical through length than their original P segment if P was chosen by the shortest-length tie break. Every edge of the excursion is itself exact, so there is no order-dependent choice of count.

These statements apply to direct chords as excursions as well. Merely taking two arbitrary links which meet earlier and later parts of P, without arranging their contacts in this manner, would not justify a weight increase.

## 2. Three-contact exchange

A *connector* here is a connected open component of J−V(P), together with its contact edges to P, or a private subnetwork in such a component. For three specified distinct contacts it must offer a simple excursion for each pair. Designate one of the three contacts as its anchor, and require that each of the two excursions from that anchor can have positive weight. The third pair need only have nonnegative weight. For instance an incident positive edge from the anchor into a connected component supplies the two positive excursions: traverse that very edge and use a simple path inside the component to the chosen other contact. The three alternatives in one connector need not be simultaneous.

**Lemma.** Fix any three distinct intervals L<M<R and an anchor interval among them. There cannot be three such connectors, with mutually disjoint interiors and mutually distinct contacts, each meeting all three intervals at its specified contacts and anchored in the designated interval.

Proof. Index the connectors 1,2,3 by order in the left interval. Write L_i,M_i,R_i for their contacts. By the two-excursion test, each family of anchor-to-other-interval contact orders must be reversed: otherwise two positive independent excursions gain weight.

If the anchor is L, the order on the original path is

    L1 L2 L3 ... M3 M2 M1 ... R3 R2 R1.

Use the following path:
1. original prefix through L1, connector 1 to M1;
2. original path forward to R3, connector 3 to L3;
3. original path forward to M2, connector 2 to R2;
4. original suffix from R2.

The portions L1–L3, M2–M1 and R3–R2 omitted from the original path are all inside exact intervals. The two original long traversals are disjoint and preserve *all* selected positive links even if other intervals lie between L,M,R. Connectors 1 and 3 give positive gain. Connector 2 need not have positive gain. Each connector is used once.

If the anchor is M, the corresponding order is

    L1 L2 L3 ... M3 M2 M1 ... R1 R2 R3.

Use the original prefix to L1 and connector 1 to R1 (nonnegative); follow P backwards to M2, connector 2 to L2 (positive); follow P forward to M3, connector 3 to R3 (positive), and follow the suffix. Again every omitted subsegment lies inside a single exact interval and every used portion is vertex-disjoint apart from successive ends. The R-anchor case is the mirror of the L-anchor calculation. This proves the lemma.

### A finite interface, not a bound on every unused child

Fix the three intervals and the anchor interval. Take a maximal family of contact triples from *different* off-path components, with no shared contact sites on P. By the lemma its size is at most two. The at most six selected P sites and at most two selected components hit every eligible triple: otherwise it could be added. The component exceptions matter; triples from the same component cannot be presumed physically independent.

Now take the union over all choices of three intervals and the anchor interval. At most

    18 binom(k+1,3) contact sites and 6 binom(k+1,3) components

suffice as a designated interface. For every off-path component outside these exceptions, a positive attachment into an interval has at most **one other interval** containing unmarked contacts, unless its own anchor is one of the designated contact sites. Indeed any two additional distinct intervals would provide an unhit triple by taking an arbitrary contact in each. This is a bound on an interface, not on how many edges may reach a designated site or component. No degree bound is presumed. These sites are not being deleted from the skeleton or declared to be full physical stars.

Thus broad off-path returns can be localized at a fixed number of exceptional contact positions/components when k is fixed. The cost is cubic in k, not the required linear overhead. Narrow two-interval returns merit a separate exactness argument.

## 3. Exactness of narrow components

Let U be an open component of J−V(P), with contact set S on P. Since J is 3-connected and the remaining P has other sites whenever a cut of size at most two could separate U, S has at least three distinct sites. More directly the capped parent edge is an edge of P's exterior and cannot connect U after all its contacts are removed. If P had only two vertices, its edge would have to be st, which was removed; so the contact claim holds. In particular a positive attachment a∈S is the **only** contact of U in its own interval: any other contact there could be reached by a path using this positive attachment and the connected interior, contradicting Section 1.

**One interval.** If all contacts are in one exact interval, every internal edge of U and every contact edge is exact. In a 2-connected graph every edge lies on a simple path between any two prescribed distinct vertices; subdivide the edge and take two disjoint links to the roots. Apply this in J with any two distinct contacts as roots. The part of the path inside U, containing the tested edge, enters and exits at distinct contacts (if the tested edge is itself a contact, that contact is its entry or exit). It is a positive excursion if that edge is positive, contradiction. The virtual edge st can occur only outside the excursion and causes no difficulty.

**Two intervals with a positive anchor.** Suppose there is a positive attachment at a, and every other contact lies in a single different exact interval I. Then every edge of U, and every contact edge except those incident to a, is exact. Apply the same argument in J−a, which is 2-connected; there are now at least two distinct contacts in I. Every tested non-anchor edge is on an excursion between distinct such contacts. This gives exactness even if the component contained extremely large varying children before doing the test: all of its varying children must be incident to the *one real anchor site*. No artificial edge is introduced at the contact labels. Furthermore any positive chord directly joining P vertices must join two different intervals and satisfies the reverse-order restriction in Section 1.

If a shortest maximum-count P is chosen, all the zero excursions of these exact return components within the non-anchor interval have length at least the actual P distance between the respective contacts. This property is only asserted for a freely length-minimized maximum path; the prescribed strand choices at unary bypasses in ratio route need not have that tie break. The count restrictions are independent of the tie break.

An additional useful consequence is that for several genuinely narrow components from distinct anchors a_1,a_2,... in a fixed interval, all other contacts in a fixed opposite interval occur in **nonincreasing order of contact clusters**: if a_i<a_j, no contact of U_i is strictly before a distinct contact of U_j on the other interval. Otherwise the two positive excursions give the forbidden exchange. Clusters can share a hub position, and no claim of disjoint physical access at that hub is made.

## 4. A bounded-footprint return inside a rigid band

Return to Mabel's hypotheses in [band W repair](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/band_w_repair.md) and [Pass 309](Pass-309.md). Here all interior links of a rigid band are nonbare. The exact links have bounded bare order and through length L by [exact two sites](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/exact_two_sites.md). At regular joints the bad pure W links form a matching even when there are arbitrarily many unused varying links elsewhere. The good exact paths have bounded skeleton length G by the good path argument of band W repair: internal D/V sites in consecutive such links have bounded-distance partners and the ordinary nonbare placement bound applies.

Take any connected exact fragment entirely in a single band interior. Include all its internal links and mark vertices with any exterior incidences (including any seam, pole or irregular contact). Let b bound the number of marked skeleton vertices. Full stars are required at the unmarked sites and the complete finite common-fold comparison license is required; in particular a bad edge leaving the chosen fragment can be truncated from its included end as in band W repair. Then the order of the fragment is bounded solely in terms of b and G, without a cap on the sizes of its W pieces.

Here is an explicit (unoptimized) depth bound. Keep just good links. A good component not containing a mark is impossible: restore its good links and internal bad links, truncate its outgoing bad links, and use the one-defect comparison. Thus at most b good components remain. In a DFS tree in any such component, root at a mark; depths are at most G. At a node, at most b child subtrees contain a mark; every other child's subtree consists of regular vertices. Suppose by induction on height that all child subtrees have at most C skeleton vertices. The conflict graph of unmarked child subtrees under direct bad edges between them has maximum degree at most C, since those bad edges form a matching. An independent subfamily of at least u/(C+1) of the u unmarked children exists.

Retain the full internal links and all good links to the ancestor stack of each selected child subtree. These subtrees share no restored link; truncate each bad edge leaving one from its included end, rather than keeping its other end. Their internal vertices, including all expanded interiors, have full degree. The only potential low sites are the ancestor stack (at most G+1) and the common apex z. Every resulting physical cycle retains its real pair price or was internal to an original piece. Thus the finite constructed graph is dyadic-free and 2-degenerate by the comparisons. A low boundary site has degree at most two, so removing it and all selected subtrees incident there removes at most two subtrees. Repeat: at most 2(G+2) selected subtrees in the independent subfamily, since otherwise a nonempty fully repaired piece remains with no low site, contrary to comparison. Hence u≤2(G+2)(C+1).

One can take C_0=1 and

    C_(j+1) = 1 + [b+2(G+2)(C_j+1)] C_j.

At most b C_G fragment skeleton vertices suffice (increase G by one if the depth convention counts vertices). This proof is the marked-fragment version of the DFS argument; it counts *actual marked joints*, not the total volume of omitted varying children. The fragment conclusion does not apply across indefinitely many bands without the separate band accounting.

Apply it to a narrow component of Section 3 lying in one rigid band. Its non-anchor internal edges are exact. If its number of inner boundary joints is bounded, its bare order is bounded. Also the non-anchor attachment edges are exact, of bounded through length. If the maximum-count path is freely length-minimized, the span of its other contact sites on I is bounded: join the extreme contacts through the connected bounded fragment and expand its exact links. The excursion has bounded actual length and zero weight, so it cannot shortcut I. Thus a narrow component of bounded footprint cannot span an arbitrarily long interval, even if the positive children at its anchor are arbitrarily large.

The outstanding narrow possibility is many boundary joints or a few real high-incidence anchor/interface sites shared by many fragments. The fragment bound is not a bound on the number of such components, and a cubic-in-k interface is not interchangeable with the needed O(1+k) overhead.

## 5. Which two-edge W links can really remain expensive?

This is a second restriction on the specific remaining d=4 obstruction. In the same untagged limit, use the **one-mark** reference-cut upgrade of [untagged reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/untagged_reduction.md#a-one-mark-improvement-for-actual-old-successes). It excludes an old successful W of logical order above the fixed-tier capture threshold at a site of an all-pairs-variable bare 2-connected patch of a fixed order. The patch condition is **every pair of logical vertices**, not just the outside contacts.

The following elementary classification supplies explicit patch types.

* Every odd bare cycle has variable simple passage lengths at each distinct pair.
* Every 2-connected bare graph containing a subdivision of K4 has no exact pair. Indeed if all paths between s,t had equal length, the parallel decomposition of [exact line](https://github.com/EvanDashRust/Conjecture-Killers/blob/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63/exact_line.md#parallel-parts-and-the-unused-branch) applies: two internally disjoint s,t paths have no cross path between their interiors, since swapping prefixes/suffixes increases total length. Decompose by components off the poles into serial chains of smaller exact blocks and recurse. The base bridges and recursively parallel/serial parts have no K4 minor (two-vertex terminal bags give a tree decomposition with bags of at most three vertices). This contradicts the subdivision. This argument is purely about lengths and does not require decorations in the patch.
* In a bare theta with distinct s,t and three private strands of lengths A,B,C, an exact pair is possible precisely when its two sites are on a common strand of length A, the other two lengths equal r, and their separation on that strand is (A+r)/2. To see this, let the separation on one strand be t. The available paths have lengths t, A−t+B, A−t+C, so equality gives the formula. For two sites internal to different strands, at coordinates x and y from s on arms of lengths A and B, the four paths via the two ends or via the third arm have lengths
      x+y, A+B−x−y, x+C+B−y, A−x+C+y.
  If all are equal, equality of the first with the latter two gives 2y=B+C and 2x=A+C, contradicting 2(x+y)=A+B since C>0. Terminal sites are covered by the same-strand calculation. Therefore all-pairs-variable thetas include pairwise different lengths; a unique shorter length with the other two equal; and a unique longer length A with the other two equal r when A+r is odd. The two-equal-shorter case with even A+r is an actual exact-pair exception on the long arm; an arbitrary theta is not a valid variable patch.

These criteria are useful for exact-link skeleton patches only after choosing true physical routes. For example a bounded topological K4 made out of a bounded number of bounded-length exact links expands to such a patch. The W site must be in the patch, not merely adjacent to an unrelated minor. For a theta, use the actual sum lengths of its strands. Every patch must be a bare subgraph of the original infinite block (all its physical bare sites are logical sites in the marked limit).

At a W midpoint with a patch of at most R sites of one of these types, the old successful open logical order is bounded by the R-tier cutoff. To turn this into a price bound, additionally require a second marked site reachable by a simple bare base path of bounded logical length, with a bounded-logical-length access to a true exterior label. A regular exact segment has such a partner at a neighboring good exact link away from its finitely many end contacts by the bad matching and bounded D/V access. Apply the actual mark-to-mark sum-of-maxima inequality of untagged reduction to any selected route through the old W including its leading slot, then along the bounded path and partner access. That route has bounded logical length when the old W order is bounded. The uniform L_0 mean bound, also for a same-label circuit, bounds the W maximum. No inference that all old W orders are bounded is made; this requires the fixed patch and nearby real partner. W represented by a bounded finite group has the same price bound when its logical access is bounded.

Consequently the uncounted W-midpoints in Pass 309 can, for each fixed R, be restricted to those avoiding these bounded all-pairs-variable patches (and the bounded end exceptions). We can take the arm cap H at least the resulting price bound before running that estimate. This is a local structural restriction rather than a uniform bound over all patch orders. In a long residual modulus-four strip, the large-price W links now have to live away from *every fixed-size* such patch as the cutoff increases. In particular a bounded all-exact K4-subdivision patch containing the site is not an acceptable mechanism for sustaining the obstruction. A long locally series-parallel, antipodal-even, or high-girth strip may still avoid all these finite tests. Establishing enough short variable patches, or closing the two-rail/narrow-contact case of Sections 2–4 without them, remains necessary.

## 6. Controls and collaborator status

[Pass310Control.js](Pass310Control.js) and [receipt](Pass310Control.json) are independent seeded hosted controls, not a proof of the marked-limit assumptions.

* Enumerated all relative orders of one through four three-contact connectors on the three intervals, with each possible anchor interval. Two chosen positive P gaps carry weight 10, connector legs at the anchor weight one, others zero. For three connectors all 108 order/anchor cases admit a path retaining both original positive gaps and gaining weight (4,698 complete paths checked); for four, all 1,728 cases (275,040 paths). For two, only nine of twelve cases have such a path. The listed sharp example has global maximum weight 20: no gain, even without requiring the two original positive gaps. Thus a universal two-connector statement would be false.
* Exhaustive theta lengths one through nine, excluding duplicate direct strands: 704 simple physical theta networks, 73,136 distinct site pairs, 104 exact pairs and 660 all-variable networks. The formula agrees with every literal path enumeration.
* 12,000 seed-generated capped graphs, 1,282 passing literal 3-connectivity test, 537,903 complete s,t paths enumerated. Selected maximum-weight shortest tie paths gave 1,551 off-path components; 79 all-contact single-interval cases, 261 positive attachments of which 43 narrow and 218 broad; 271 positive chords between distinct exact intervals. The exact/non-anchor assertions pass. These controls contain arbitrary integer weights and positive surrogate lengths; no simulated expanded physical host is claimed.

[Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/tree/69297e84f5cc786c83a8a959975ac6d35f89bef2/Research/Erdos64/work/astra63) remains the two-shift length-three proof. [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/tree/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front) keeps written 1448/775 and full Lean 17/9; 28/15 remains conditional on the high-arity loss. [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/tree/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence) unchanged at the start and mid-pass checks. No new unrestricted numerical jaw is asserted. The one-ended untagged case still requires actual linear overhead for modulus four or another global transfer, and the tagged finite-block case remains independent.

## Addendum — Retain the exact local Eastern menu constant

A supplementary campaign audit, independently checked against Eastern's [Separated, §§2–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/menus/Separated.md), preserves the existing graph steps and sharpens a rounded local coefficient. In that theorem the independent menus all contain a common dyadic factor times {5,6,7,8}. In the nonempty 2-core let u,e_0 be order and size, m≥u/3 the maximum matching size, and b the independence number of its triangle-free conflict graph J. Eastern has e_0≤2u−2−b. Consequently the same conflict count gives |E(J)|≤e_0−2(u−2m)−m≤3m−b−2. Keep the affine Shearer slope s=f(5)−f(6)=1941/81770 and f(6)=2000/8177 exactly. Then b≥m f(6)+s(2b+4), so

    b ≥ (625/2434)m + 1941/19472.

It follows that e_0≤(13979/7302)u−2−1941/19472. Adding back each noncore site at a cost of at most one edge and using 13979/7302>1 gives, for v terminals and a nonempty core,

    |E(A)| ≤ (13979/7302)v − 2 − 1941/19472.

A forest separately satisfies |E(A)|≤v−1 for v>0. The coefficient 13979/7302=1.9144 improves 23/12=1.9167 in the original restricted menu theorem and its six-row application. Fractions recomputed exactly; no altered structural premise, Lean replay, or transfer to the high-arity loss is claimed. This is not a new global density jaw.
