# Pass 291 — Exact tree-order accounting and power arms to every private relay outlet

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** Mabel's new terminal-tree comparison supplies an important generalization of the connector test. We give exact order accounting showing that a doubled tree of reassembled ordinary pieces is *no larger* than its original unfolded physical support, despite the double rail; therefore the comparison is licensed at the finite actual minimum without a growing-sequence assumption. Combining it with the bounded-fold alternative of Pass 289 yields a stronger relay theorem than Pass 290: every surviving private outlet at the first or second layer has a real power arm back through its original folded body to a true label. The earlier alternative of a fresh-to-fresh path that misses the carrier is no longer needed for these relays.

## 1. Signed connector budget

Use the parent-free full physical expansion X of a simple 3-connected logical torso, a=number of original anchors. Both omitted marker endpoints belong to Y, a set of k actual labels. As in [Pass 284](Pass-284.md) and the principal's exact series geometry, normalize each real nonbare slot e to its actual list of ℓ_e ordinary two-terminal pieces, each with two bivalent ports and full internal degrees, and its number t_e of physical unit joins. Identifications have zero cost. Write its exact physical menu

    A_e = t_e + sum (ordinary passage menus).

A bare slot has ℓ_e=0,t_e=1. There are ℓ_e+1 potential joins along a slot, so

    lambda(e)=t_e-ℓ_e <= 1.

In particular a double contact at either original anchor implies a zero-cost end join and lambda(e)<=0. Both single contacts can still yield lambda<=0 because of an internal identification. For an actual simple logical path P, let lambda(P) be the sum of these integer charges. This is not the physical price; it is the count of paid joins minus the count of ordinary pieces.

The assumptions include the exact physical serial representation and private interiors, not just maxima of the through-price sets. No cycle is tested using lambda rather than physical lengths.

## 2. A precise review of the terminal-tree comparison

The principal's new [terminal trees](https://github.com/EvanDashRust/Conjecture-Killers/blob/db6ccce9682e20f523c703d9a2176bf071b183e5/Research/Erdos64/work/astra63/terminal_trees.md) reassemble a tree joining d>=3 marked arms as two rails with the ordinary lists of any original tree link distributed over its two copies, and each arm joining corresponding sites across the rails. A branch site has total tree degree plus number of arms at least three. Each original link gets two additional available joins, each arm one, allowing zero identifications, unit edges and at most one extra bivalent. The unique disjoint pairing of an even set of marked leaves on a tree is determined by parity across each edge cut. Thus a simple cycle crossing the rails must use **exactly two** arms, and pays the menus of both plus those on the unique original tree connector. No physical terminal sum of more than two arms is silently equated with a simple cycle.

For each tree link or arm e let k_e be its number of ordinary pieces and t_e its true extra price (bare units and real unit joins). The number of extra bivalents in the comparison is at most

    beta = s + sum_arms (t_e-k_e-1)_+
             + sum_links (t_e-k_e-2)_+,

where s is zero except when one retained three-socket piece uses its unused socket as an extra bivalent. Demand beta<=1. With two arms there is instead a ring of all K pieces, t total unit price. **The correct conservative two-arm budget is**

    s + (t-K)_+ <= 1.

The displayed two-arm sentence in terminal_trees.md uses (t-K-1)_+, inconsistent with its subsequent ring construction and last example. The latter correctly permit K ordinary joins and at most one extra paid unit (two pieces permit t<=3, with one spare). We use that construction, not the off-by-one expression. Two pieces with both terminal edges and t=0 have the separate ordinary duplicate-price-two exception; the corresponding real physical path may have length two, but cannot be a length-two cycle in a simple graph. For a *single* successful folded pole and bare return of length 1 or 2, add that short return between its nonadjacent terminals instead; the degree test is the same.

### The order budget is exact for an embedded tree

Suppose the original connector tree and ordinary pieces are genuinely present with private interiors in X. Each attached arm ends at one actual Y label, or is a successful folded body with its two different real Y labels represented by one new private leaf. Different arms can share actual labels, not their open interiors. For one prescribed exit keep its three-socket core and its actual final unit edge, consuming the spare s=1. In that case omit its other label incidence. A pure label arm with no folded body is also permitted; its ordinary prices must be positive.

Let d be the number of arms, q the number of distinct actual retained label sites, n_T the number of actual branch anchors in the suppressed connector tree, K the total number of ordinary pieces, t the total paid units, and V the sum of their individual orders (before identifying any terminals). Suppress degree-two connector anchors into the real list and extra paid price; no physical edge is lost. Let J denote the actual unfolded physical support, counting each true label once. Comparing to a version with d **separate artificial arm leaves** representing the actual labels, its original order is

    |J| + d-q = n_T+d+V - (K+n_T-1+d) + t
                 = V-K+t+1.

Indeed each of the n_T-1 tree links and d arms has k_e+1 joins, counting a bare link as one join. A cost-zero join pays minus one vertex, cost one pays zero and a longer join pays its extra subdivisions. Vertices identified by distinct joins are counted only once. The formula also holds for an arm attached directly to a body entry. It follows equally by expanding the actual physical path interiors first and then splitting every shared label once per arm. An arm with two real label leaves replaced by a single private folded terminal changes order only through this label-count identity; no body open vertex is removed.

The doubled-rail comparison has exactly

    2n_T + V - (K+2(n_T-1)+d) + t = V-K+t+2-d

vertices before a possible duplicate-edge exception. Therefore its order is

    |J|+1-q <= |J|.

The equality is the new accounting observation: duplication of the branch anchors is canceled by the additional rail joins, and the artificial arm leaves are eliminated. The two-arm ring similarly has V-K+t=|J|+1-q vertices. For the one-pole short-return case this is just the usual count of one or two retained edges. The count remains valid even if some joins contract whole bare rail links: they identify along forests, while a positive-price arm cannot collapse into an identification of the two rails. In the comparison each ordinary piece is used once, not copied with both rails.

The original J is a genuine subgraph of the opened physical body, hence below N. In a fixed comparison class it suffices to have |J|<=b_*. Thus **no additional upper bound on the duplicated tree's order is required** here, regardless of the number of branching sites, long series or shared labels. This verifies the license (2) in the terminal-tree result by the actual comparison size, rather than its looser displayed upper estimate. The simple graph and degree checks, including the possible price-two duplicate, are as in that proof. If the forced price closes at the same actual label, it is a physical dyadic (a two-edge cycle at a single label is excluded by physical simplicity). Otherwise it is a true power-price opening between distinct labels. All per-pair substitutions use only that pair, never a fictional simultaneous choice of mutually incompatible paths.

## 3. Two exact power-arm permissions

Consider one successful folded body with true bivalent entry b and true labels y,z. Its physical label leaves are kept unmerged until the comparison. Let P be an exterior logical connector from b to any other actual anchor x, with private open slots, missing the body and all other labels internally. There is **no requirement** that x belong to the previously forbidden labels Y.

**Union menu:** if lambda(P)<=2, there is an actual power-price path from one of y,z **to x**, through the body and the connector at the real price. To see this, form the two-arm ring with one ordinary pole from the body plus the ordinary pieces of the connector. Its K=1+sum ℓ_e and t=sum t_e obey t<=K+1. If K=1 the connector is all bare, length at most two, and one uses the nonadjacent-terminal short return. The order comparison is licensed by §2 (or directly adding the short return). Any forced dyadic outside constituent pieces traverses the body's terminal passage and the complete connector, so the split path ends at a true old label and x. It may not be a path between the two old labels avoiding x. If x is an old label, an actual same-label lift would be impossible, as before. A direct power-two path can be treated without a length-two simple cycle.

**Prescribed menu:** if lambda(P)<=0, this works **separately for either specified** old label y or z. Remove the other label incidence; use the core with entry and inward neighbor of the chosen label as terminals, and allow the unused socket as the one spare bivalent. Pay the last label edge by adding one to t. Then

    t_new - K = lambda(P)+1-1 <=0,

so the spare budget s=1 is sufficient with no further bivalent. A nonempty connector with lambda<=0 contains an ordinary piece, so K>=2 and the ring comparison is valid. The original two true arms need not admit the same power, and their choices need not be compatible within the body. All prices include the actual connector, not a purchased virtual lead.

For two different successful bodies joined at their true entries by a private logical connector P, the unprescribed menus force a power opening between true labels whenever

    lambda(P)<=3

since K=2+sum ℓ_e and t=sum t_e. This includes **three** arbitrary true slots, improving the simple one-defect fold of Pass 290 which permitted two automatically. It also includes arbitrarily long connectors offset by real identifications. One may prescribe one of the two actual exits if lambda(P)<=1: the extra edge costs one and the extra bivalent consumes the spare. These are exact permitted budgets, not just upper estimates of physical path length.

## 4. Higher-rank connector charges into sparse labels

Use the folded-pole branch of [Pass 289](Pass-289.md) or a real family of successful folded poles from the principal's density theorem, with disjoint non-Y supports including actual entries, at most S anchors per body. All old labels lie in Y. A connector tree in the actual exterior can use at most three of these bodies as arms for the following local charging argument. For an arm from a branch site to a body's entry along P, it has one extra ordinary pole in its list, so its excess above the arm join allowance is (lambda(P)-2)_+. A pure return arm ending at an actual Y label has excess (lambda(P)-1)_+. An internal branch-to-branch link P has excess (lambda(P)-2)_+. Allow one total extra unit (or consume it by the prescribed-label spare).

In particular three private paths from a common exterior anchor to three distinct bodies, each of lambda-cost <=2, are enough for a forced power opening. The corresponding pair connector through their common hub may have cost four, so the two-arm ring by itself would not suffice. This really uses one simultaneous terminal tree with three arms. Its order comparison was verified in §2. This generalizes Pass 290 beyond a tree with at most one weak joint in the directly selected subgraph.

For any collection of such private witness supports with <=R-1 non-Y anchors, choose one forced power path per witness. The actual paths have mutually disjoint open interiors, logical step count <=R and distinct old Y labels; hence the pair charge P(R) k applies with

    P(R)=1+A(1+floor(log_2(LR))),

as in Passes 288–290. At fixed comparison discard unfolded supports exceeding b_* first. The full original support bill is <=H0 a, H0=1+2C_E+2hW, because each real slot is charged at most twice and no non-Y anchor is reused. Add H0 a/b_* to the charge count; no extra factor for doubling the tree is needed. At actual N no such discard is needed for the comparison itself.

## 5. Nonpositive slots and small private relay components

The graph of slots with lambda<=0 is an **induced forest component by component** at actual N. Indeed any simple logical cycle of at least three edges has lambda-sum >=2: if bare-only this is immediate; otherwise assemble all the normalized ordinary pieces around one ring of the given sum of paid joins. When K>=2 and t<=K+1 the ring has at most one bivalent and its physical order equals the actual old support order (V-K+t). If K=2 there is no zero-join terminal-edge duplicate, since a simple logical cycle with at most two nonbare slots has a paid bare edge. For K=1 there are at least two bare edges and t<=2 leaves the legitimate two-edge return. All crossings lift unchanged, contradiction. The same inequality is the first-margin argument of [Pass 284 §2](Pass-284.md), now at the level of the actual serial constituent lists. A cycle of nonpositive edges violates it, and a positive edge inside a connected nonpositive tree would close a circuit of total lambda at most one. Thus such a tree has no positive chord. The fixed-comparison version need not assert absence of arbitrarily long cycles; for the local spacing proof below, even a nonpositive connected region with cycles may be handled by its shortest internal paths. Only the actual used supports need have tested order.

Consider F>=c a bounded successful body records with at most S anchors each, k=o(a) old labels. Choose fixed t>=4/c and r>=3t+10; r counts the total connector anchor/edge budget (we choose this enlarged allowance to include three simultaneous arms). Make a maximal packing of disjoint short witnesses of these three types, avoiding open bodies other than their designated arms and avoiding Y internally:

1. a connector between two entries with lambda-cost <=3;
2. an entry-to-Y connector with lambda-cost <=2;
3. a three-arm star to different entries as in §4 with each arm lambda-cost <=2.

Restrict their total connector size to at most r real logical steps and r+1 connector sites. Remove all selected open bodies, their entries and all connector anchors outside Y. Call the removed set Z. The number selected is at most P(3S+r+2)k at N and |Z|=O_{S,r}(k). At most three records per witness are lost. At fixed comparison add the order-discard term from §4. After removal no such witness exists disjoint from Z and the other retained bodies, by maximality. All comparisons retained the actual normalized constituent prices, so expensive slot series do not spoil this sparse deletion count.

Make the exterior base off Y,Z, deleting the open parts of all retained bodies but leaving their entries, as in Pass 290. Let Q be a component of its nonpositive-slot subgraph. Two retained entries in one such component cannot be connected by a path of at most r logical steps: it would be a pair witness of cost <=0. The cardinality-t ball argument thus bounds the number of entries in components of order >=t by a/t (balls of radius t-1 at such entries are disjoint). Retain the other entries with their entire small Q_i, of size <t. Each such component contains just that entry. Its internal connection from entry to any chosen vertex uses only nonpositive slots.

In the surviving exterior base the **ordinary logical distance between different selected Q_i is at least four**. Otherwise join their entries along nonpositive paths within each small Q_i and a shortest connecting path of at most three external edges. Its cost is <=3 and total logical length <=2(t-1)+3, contradiction. Trim at the first visits to the other components or entries when necessary; no route may cross an open body. Equally no Q_i has a path of at most two exterior edges to Y, since the entry-to-Y version then has cost <=2.

There is also a genuine **second-neighborhood capacity two**: an exterior site x is at ordinary distance at most two from at most two different selected Q_i. If three such components existed, the separation already proved implies that all three distances equal two. Their shortest paths to x have disjoint interior sites, none meeting a different Q_i, since an earlier shared site would give distance <=3 between components. Connect them to their entries along the private nonpositive paths. The three arm costs are <=2, and total connector order is within r; this is a forbidden three-arm witness. This conclusion does not assert that pairwise connectors of cost four already force a dyadic.

Finally clean sparse damage from Z out to **two** exterior steps from Q_i. If there is such a path in the original exterior to Z, use the first hit of Z, and the internal nonpositive link from entry. Its cost <=2. The intermediate site, if any, lies in the surviving exterior and outside the other Q regions; these intermediate sites are disjoint across records because the surviving Q distances are at least four. If an intermediate site belongs to Y, the preceding original Y-return exclusion applies; removed sites are paid at their first hit. Use the one-body return charge with label set Y union Z, all its sites actual anchors. The number of dirty records is O_{S,t}(|Y|+|Z|) (plus the fixed-comparison size term). Discard them. A linear collection of clean Q_i remains, since t was fixed large and k=o(a). In the fixed-comparison variant fix t,r, then make k/a small and b_* large in these explicit estimates.

## 6. Two layers of private outlets, each a true adjusted power arm

For each clean Q_i let W_i be the original first exterior neighbor set off Q_i and the body's open sites, and X_i the original second exterior layer off Q_i,W_i. All are in the actual exterior base and avoid Y and Z. There are no hidden original incidences across the removed open bodies: they meet the base only at their own entry and true labels. Any different entry within distance two would already yield a short excluded pair. Cleanup included an original adjacency to Z or a first-step site adjacent to Z.

The W_i are disjoint and have **no edge to W_j** for i!=j, since otherwise the Q_i would have distance <=3. Every X_i is disjoint from every different Q_j and W_j for the same reason. The X_i may intersect one another, but every exterior anchor appears in at most two of them by the three-arm test. Each slot at the boundary of Q_i is positive lambda=1: a nonpositive slot would reach a site of that same component and no deleted boundary site was omitted. In its exact series formula all joins are paid, so both original end contacts are single. These observations are independent of the physical through prices.

Take the full real support consisting of the original private unfolded body, Q_i, W_i, and every slot incident to Q_i or W_i in the exterior, counting X_i as exterior label sites. Original full stars of the first two relay layers are now present. This does not add the full stars at X_i. The sum of these unfolded physical orders is at most

    (3 + 2 C_E + 2hW) a,

by disjoint original body+Q+W anchor sets, multiplicity at most two for second-layer labels, Y ends paid by incidences (absorbed in 2 C_E a), and each real slot interior counted at most twice. If a slot has both endpoints at selected anchors of different records it appears at most twice; the stronger distance exclusion usually prevents even that. This is a global bill, not a claim that degree of a chosen W site is uniformly bounded without thinning.

Thus after discarding high-bill records one obtains linearly many **bounded physical** relay regions; the size bound depends on the already fixed c,S,h,A,t. Their second-layer sets are nonempty, since otherwise the body plus Q_i plus W_i has just its two old exterior Y labels, contradicting original 3-connectivity when there are other original anchors outside. For the same reason W_i is nonempty. Each retained second-layer set now has bounded size B. A greedy independent-subfamily selection on their overlap graph loses at most a factor B+1, since each exterior site occurs in at most two second-layer sets. All the final physical supports are disjoint except reuse of old labels Y.

**Every** site of W_i and X_i, not just one chosen outlet, has a genuine power-price arm to at least one of y_i,z_i through the old body. Use a nonpositive path from b_i to a suitable site of Q_i, append the one-edge (W_i) or two-edge (X_i) exterior path. Its lambda-cost is <=1 or <=2 respectively. Section 3 forces the true adjusted power path from a real old label to this outlet. The crossing comparison requires passage through the body, so there is no alternative in which it is merely a fresh-to-fresh opening that misses the old piece. For a site within Q_i other than b_i, the connector cost <=0 also permits prescribing either old label individually. For a fixed comparison the retained bounded full support licenses all these separately.

One use chooses one outlet per region; individual alternative paths to different outlets of the same region need not be disjoint, nor realize the same power. Across different regions the chosen physical paths and their fresh ends are private except at the old labels. In particular we now have linearly many bounded short-carrier-preserving relay records with an entire private two-layer supply of *adjusted* power arms. This improves the two-type alternative of Pass 290: its fresh-to-fresh bypass is unnecessary here. It does not yet show that suitable new outlets have an exterior connector of the complementary physical length, or that the upper vise closes for the strong-front branch of Pass 289.

## 7. Collaborator audit and next target

Latest Mabel head [db6ccce](https://github.com/EvanDashRust/Conjecture-Killers/commit/db6ccce9682e20f523c703d9a2176bf071b183e5) (18:44 UTC) supplies [two-child routing](https://github.com/EvanDashRust/Conjecture-Killers/blob/db6ccce9682e20f523c703d9a2176bf071b183e5/Research/Erdos64/work/astra63/two_child_routes.md): two sibling three-socket blocks with the same actual labels can be traversed with independent complete internal turns for every specified parent pair in a 3-boundary graph with apex completion. The [binary transit consequence](https://github.com/EvanDashRust/Conjecture-Killers/blob/db6ccce9682e20f523c703d9a2176bf071b183e5/Research/Erdos64/work/astra63/binary_transits.md) gives 2^h independent leaf choices per branch at fixed height, and 2^(h+1) on a two-branch cycle, with unused branches providing fixed exterior contacts. It also derives the necessary bare-step budget b >= mu(sum maxima)-C_R on such cycles because the leaf and nonbare slot margins must be paid by ordinary steps. It supplies no upper bound on that b. Its [repeated-turns control](https://github.com/EvanDashRust/Conjecture-Killers/blob/db6ccce9682e20f523c703d9a2176bf071b183e5/Research/Erdos64/work/astra63/repeated_turns.md) shows that wide-looking price grids, repeated pairs, short shifts and unit turns alone need not force a cycle in a degree-relaxed physical host, with many extra bivalent sites and without the requisite positive true-slot interval margin. This is a real scope restriction, not an unrestricted counterexample. We have used the terminal-tree comparison only with genuine full pieces and corrected the two-arm spare count as noted. No claim of a uniform density as h grows is made.

Our next target is to connect the new private first/second-layer power outlets at exact true prices, or combine the charge-aware tree spacing with Mabel's repeated-pair binary routing so that the otherwise unpaid ordinary intervals are bounded or must carry independently adjustable pieces. A naive positive-density family of equal power arms is insufficient: if roots on a bare rail all occupy positions divisible by 4p, their pair distances cannot be 2^j-2p for higher powers 2^j. A nontrivial connector charge, independent menu, or physical alignment is essential. The opposite strong-front alternative and unrestricted finite minimum remain unclosed.

Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf).

Independent [order/count controls](Pass291Control.js) and [receipt](Pass291Control.log): 1,600 sampled mock connector trees, 976 simple comparison cases including 933 with shared actual labels and 517 one-spare budgets; 424 duplicate exception cases. All checked old/comparison order differences, degree counts and shared-label accounting. A three-arm example has original order 15, comparison order 14 and no bivalent, even though each pair pays four bare units; the two-piece rings with three and four units have one and two bivalents respectively. These are mock pieces with their own dyadics; this is not a nonexistence test or proof replay. No collaborator script executed; the new comparison accounting and relay extension are written results.
