# Pass 516 — Repair the crossed rim approaches, and recover private long returns across scales

30 December 2026 UTC. Follow [Pass 515](Pass-515.md). The preceding quota-flow theorem supplies paired approaches from almost every large source cycle, but permits the approaches to cross other source rims. Moreover a maximal target packing may meet a source cycle in just one vertex, where a second approach cannot be inferred by simply reading off two existing contacts.

Here the singleton-contact case is resolved by an explicit **physical crossing repair**. Truncate each access at the first other source cycle and use a red/blue partition of the source cycles. Red cycles contribute genuine long donor arcs from their sole target contacts. Blue cycles pair the incoming tips on their own real cycle with disjoint subpaths. This turns even severe crossings of the original approach paths into actual mutually private target-to-target ears with distinct tips. A weighted flow cut protects nearly all source-cycle mass, and using several distinct access starts makes the individual donor arcs genuinely adjustable. Together with the simple multi-contact arc matching, this gives a scale comparison between an arbitrary bank of large cycles and a maximal packing at a smaller threshold: either substantial physical overlap, or a large private bank of long actual returns. The remaining restriction is the exchange/forest problem between the target bins, not the availability of genuinely private returns.

## 1. Weighted quota on singleton-contact source cycles

Let G be a finite simple dyadic-free graph of order at most the one-defect minimum N. Use the polynomial local cycle-cut theorem of [Pass 515 §1](Pass-515.md#1-a-local-polynomial-cycle-cut-theorem): when H contains every degree-below-three site, and all components of G-H **meeting a designated disjoint bank of cycles of lengths at least L** have circumference below L, their total physical length is at most

    K |H|,      K=B(L) J,    B(L)=C L^d,                  (1)

where L>=4, J bounds the number of possible physical power prices, and C,d are unevaluated absolute constants. It is not required that components missing the bank have small circumference. This is the written transfer of Mabel's polynomial component chain-price result, not an independently formalized absolute vertex bound.

Let X be an actual set of x sites containing every original deficient site. Fix a packing of disjoint actual cycles of lengths at least L in G-X, maximal under adding another such cycle. Write W for the union of their real site sets. Thus G-X-W has circumference below L.

Take a second bank Q of pairwise vertex-disjoint actual source cycles in G-X, each of length s_i>=T>=L. Each Q_i meets W by maximality. In this section consider just the k_1 source cycles meeting W in exactly one site. Denote their distinct sole contacts by w_i, and their total length by m_1. All their other vertices lie outside W. Reserve every w_i by putting

    X' = X union {w_i : i a singleton-contact source}.

Then |X'|=x+k_1. The target set is W'=W-X', not the union of a newly optimized packing. A component avoiding X' and W' avoids the entire original W, which is the property we will use.

Choose any integer A>=1 and partition W' into groups of capacities c_g>=1 with |g|<=A c_g, e.g. one per site (A=1). Fix a positive integer b and give each singleton source cycle quota b, with the contact w_i forbidden by X'. In the vertex-split network permit paths to cross other source cycles, stop them at the first W' site, and use the group capacities on that side. Each actual vertex has capacity one. The only alteration to the whole-source quota variant of Pass 515 is the extra deletion of all sole contacts.

Assume

    T >= 2 A b K.                                          (2)

Take a maximum integral flow in this network, of size t. Call a source served if exactly b paths originate on it. Then the following weighted statement is stronger than just charging the number of unserved sources:

    sum_(i not served) s_i <= 2 K (x+k_1).                 (3)

Here s_i is the **whole original length of Q_i**, not the number of its accessible surviving sites. Long or unbalanced rim lengths require no common upper bound for (3).

### Proof of the weighted loss

Choose a minimum cut in the actual network. Let I_0 be the set of source-cycle capacity arcs cut, and k_0=|I_0|. The cut pays b k_0 there. As in Pass 515 §3.3, omit these cycles from the source bank to be tested; do not delete their physical vertices. Delete X', actual sites with cut split arcs, and all actual vertices of cut target groups. This gives a real set H with

    |H| <= x+k_1+A(t-b k_0).

Any component of G-H that meets a surviving site of an uncut source cycle avoids W'. Indeed a connecting path stopped at its first W' site would survive the flow cut, even if it crossed one of the omitted source cycles, because traversing other source cycles is allowed in this flow. It also avoids W∩X' by deletion. Hence all such source-bearing components have circumference <L.

Apply (1) to the original uncut source cycles, including their removed sites in their original length. For their total S_U this gives

    S_U <= K[x+k_1+A(t-b k_0)]
        <= K(x+k_1) + K A b(k_1-k_0)
        <= K(x+k_1) + S_U/2,

where the last step uses (2). This applies if the uncut bank is nonempty; for an empty bank the same conclusion is immediate. Thus S_U<=2K(x+k_1).

In **any maximum flow**, every forward arc of a fixed minimum cut is saturated (and the backward flow across it vanishes), by the equality of net crossing flow with cut capacity. In particular every source in I_0 has its full b units of flow and is served. All unserved sources belong to the uncut bank U and their total length is at most S_U. This proves (3). It was important not to pay large source cycles at a cost equal to their orders simply because their source-node arcs were cut.

All chosen paths are vertex-disjoint in the original graph, and their final sites in W' are distinct. They may still traverse other singleton source cycles. We next remove exactly this difficulty rather than recasting those paths as disjoint connectors of the whole rim bank.

## 2. Turn the crossed paths into actual private long returns

First take one of the b paths at every served source cycle. The additional choice when b>1 is treated in §3. Fix a chosen path from Q_i. If it meets any other singleton source cycle, stop it at the first such contact. Otherwise keep it up to its real final W' site. In either case trim its start to its last contact with its own original cycle before that stopping site. This is well defined since the path starts on Q_i but not w_i. The resulting prefix link has these exact properties:

* Its initial tip is a real site of Q_i different from w_i.
* Its final tip is either in W', or on a **different** Q_j, necessarily outside its forbidden w_j.
* Its open interior misses W and every singleton source cycle. It cannot meet W' before its true final site by the chosen flow convention, and the other W sites were all deleted.
* All prefix links are globally vertex-disjoint, even when many arrive on one receiver cycle. They are subpaths of distinct vertex-disjoint actual flow paths.

This is a collection of real links, not a graph with a separate copy of an arrival vertex for every link. Some may end directly at a target rim, others at source cycles that also have their own assigned paths or were unserved. They need not be matched at this stage.

### 2.1 The red/blue partition preserves a fixed fraction of the real donor mass

Color **all singleton source cycles** red or blue. Retain a link from a red source to W', or from a red source to a blue receiver. By independently fair colors a direct link survives with probability 1/2; a link between two distinct source cycles survives with probability 1/4. Thus there exists a coloring whose retained donors have total length at least one quarter of the total length of the served sources. The weight assigned to a donor is its actual s_i. This argument needs no bound on the indegrees of receivers or their true orders.

For every retained red donor Q_i, follow a real arc of Q_i from its sole W contact w_i to the initial tip of its retained link. Choose the longer of its two physical arcs, of length at least s_i/2. This arc has no other W site, no contact with another donor or receiver cycle, and meets the link only at its initial tip. The link then reaches W' or a blue receiver. Different such donor arcs and their respective links are private except for their indicated contacts (which are all distinct actual vertices). A blue receiver's own old outgoing flow path is not used.

### 2.2 Pair receiver contacts along their actual cycles

Consider any blue receiver Q_j. Its forbidden w_j cuts its physical cycle into one real path, with w_j adjacent to the two end sites of that path. List the incoming prefix-link tips in that path order. Pair tips 1 and 2, 3 and 4, and so on, using the path segment between the two real tips. The segments of different pairs are vertex-disjoint, and none contains w_j. Each joins the two incoming donor-link paths to form a simple W-to-W return between the two distinct original red donor contacts.

If an odd last tip remains, use the suffix of the same receiver path and its final edge to w_j. This gives a simple return from its single red donor contact to the blue receiver's sole W contact. The suffix misses all previously selected pairing segments. No additional actual spare path from the blue cycle is presumed. Any link directly reaching W' already forms a return on concatenating its longer red donor arc.

Every return in the resulting family has two distinct actual tips on W, with no other W site. All tips are distinct across the family: each red contact w_i is used once, each blue contact w_j at most once for the optional odd suffix, and the direct tips on W' were all distinct and excluded the reserved contacts. The entire open interiors are mutually private. This follows from the private original prefix links missing all source cycle interiors, the distinct red arcs and the disjoint receiver path segments. The argument remains valid if many different links ended on one blue receiver from complicated original crossed flow paths. Those flow paths were shortened at their first different source contact, so their unused remainders do not occur in the returns.

There is at least one return for each pair of retained donors (and possibly more for direct links or odd receiver groups). Every return contains at least one genuine donor arc of length >=T/2. Its price is therefore at least T/2. Give each return a charge equal to the sum of the lengths of its one or two retained donor arcs, ignoring the actual nonnegative length of the receiving path and the prefix links. This charge is <= its actual price. All charged source arcs are actually disjoint and each retained donor is used once.

Using (3) and the color choice, we have proved

    total singleton-bank charge >= [m_1-2K(x+k_1)]/8.      (4)

If the right side is negative use zero. If the source bank has a common upper length U, each charged return has charge <=2U (although the actual path may be much longer). This last bound does not depend on the length of any original crossing flow path. It will allow counting bridge exceptions in an actual later exchange without assigning them an unsupported bound on their complete true price.

This result is not simply a count of paths to a packed vertex set. It gives positive-length, genuine, private returns to the physical packing, with real two-tip paths through actual source cycles. The crossing-repair on the receiver is why the source quota does not have to avoid other source rims in advance.

## 3. Independent adjustable donor transits using a larger quota

When (2) holds with b>=2, every served source has b distinct assigned paths. Make the first-other / last-own truncation for each candidate individually **before** choosing one. Their candidate start locations on the physical donor cycle are all distinct: the original b paths were vertex-disjoint, and truncation keeps actual sites of those paths. The argument does not assume that their original starting sites are the eventual relevant contacts.

List the s_i sites of Q_i cyclically from w_i, at coordinates 0,1,...,s_i-1. At an offered start d, the two arcs have lengths d and s_i-d, with difference

    Delta = |s_i-2d|.

Only one possible site is exactly antipodal to w_i (and none for odd s_i). Thus even b=2 guarantees an offer with two genuinely distinct arc lengths. For b>=8 choose

    a = floor(b/8),       g = floor(b/4).

At most 2(a-1) possible start positions have min(d,s_i-d)<a, and at most g+1 positions have |s_i-2d|<g. Their union has size strictly less than b. Therefore at least one of the b actual offers on this donor satisfies

    min(d,s_i-d)>=a,       Delta>=g.                      (5)

For 2<=b<8 use a=g=1, as above. In particular this is a difference in actual physical edge length, not a difference of logical steps, and no arithmetic property such as gcd one or two is asserted.

Choose one indicated offer at each served source, then run the same weighted red/blue and pairing construction. Choices on different donors select different actual original paths, so the private prefix-link argument is unchanged. Both alternative donor arcs meet the chosen link only at its true initial tip and miss W elsewhere (since the source has a sole W contact). The red donor cycles are all separate from every blue receiver and selected prefix-link interior. Thus in a final return with two donors, each may independently use either of its real arcs; for a single donor either arc works, all endpoints unchanged. This supplies a **simultaneous genuine private two-price passage** on every retained return (and two independent changes on a paired donor return). Each route has length at least a, and each retained donor contributes a selectable change of magnitude at least g. The longer choices still give the total mass bill (4).

This extension matters if a hierarchy of physical scales permits b itself to grow as a small power: (2) needs T much larger than A b B(L)J, but not a raw interval test or a pointwise price bound on every internal body. The resulting wide changes do not by themselves supply a consecutive interval or ensure the dyadic residue. They are actual physically compatible choices available for a subsequent selection of scales.

## 4. Multiple contacts: return mass from true arcs of the source cycles

Return to the full source bank Q, and let m_2 be the total length of cycles having r_i>=2 distinct actual W contacts. Write b_W for the total physical overlap |(union Q) intersect W| (all sites distinct across Q). Thus b_W=sum_i r_i, including the k_1 singleton contacts.

Fix a real integer D>=L. Each multiple-contact source cycle splits at its successive contact sites into r_i actual arcs, each of positive length, with its open interior outside W. The total of their lengths is exactly s_i. Call an arc eligible if its length is at least D. The sum of lengths of the shorter, ineligible arcs is at most D r_i. A one-edge portion actually using a packed edge is automatically ineligible.

Choose a matching of arcs on the cyclic list of r_i contact vertices (for r_i=2 the two complementary arcs are two distinct options with the same endpoints). Among the r_i rotations of the consecutive disjoint matching with floor(r_i/2) arcs, each position occurs in exactly floor(r_i/2) choices. The fraction is at least one third for every r_i>=2. Weight each arc by its length if eligible and by zero otherwise. The best rotation then gives eligible arcs of total length at least one third of the eligible mass. Discard ineligible arcs from the matching. The surviving arcs are actual returns with distinct real tips, mutually private, and of length at least D. The construction is independent on each vertex-disjoint source cycle; endpoints can never coincide between different cycles.

Consequently the multiple-contact family alone supplies a bank of long returns with charge

    total eligible return length >= (m_2-D b_W)/3.          (6)

Here we may use only the multiple-contact overlap in place of b_W if desired. No quota flow or extra connecting path is used in this class. The proof is about actual arc lengths, including the case of two contacts to one rim or contacts on several different rims. Each selected return has charge equal to its real arc length and <=U if the source lengths are bounded by U.

## 5. Whole source bank across physical scales

Let m'=m_1+m_2 be the total source order, k the number of source cycles, all lengths in [T,U] if an upper cap U is desired. The upper cap is irrelevant to the existence of the weighted return bank itself. Assume (2) for a quota b>=1 and take

    L <= D <= T/2.

The singleton bank of §2 has all prices >=T/2. The multiple-contact bank of §4 has all prices >=D. They need **not** be used together: a prefix link from the singleton construction could cross an unselected multiple-contact source cycle. Choose the one bank of larger charge. This gives the physical comparison

    sum_(e in selected bank) rho_e
        >= (m' - D b_W - 2K(x+k))/16,                     (7)

where rho_e is nonnegative actual donor-arc charge, no larger than its real return price, and <=2U if the entire source bank has cap U. All returns have mutually private physical interiors and distinct W tips. To check the constant, (4) bounds the singleton charge by at least (m_1-2K(x+k_1))/8, and (6) bounds the other bank by at least (m_2-D b_W)/8 (a negative right side is harmless). Their maximum is at least half the sum. No attempt is made to combine their crossing supports.

In the important regime T>=max(16K,2AbK), x<=m'/(16K), we have 2K(x+k)<=m'/4, because k<=m'/T. Hence either

    b_W >= m'/(4D),

so a large physical bank of source vertices is already on the target rims, or

    sum rho_e >= m'/32,                                   (8)

with actual private returns each of price at least D. In particular in a dyadic length shell U<=2T the return count in (8) is at least k/128. The proof pays the source-cycle count only through the absorbed term 2Kk; it does not leave an uncontrolled term proportional to the number of remote target rims.

### 5.1 Apply to Mabel's growing interior cycle supply

Take a raw ordinary body of true maximum terminal passage p, of order below N. Mabel's [polynomial cut packing theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/polynomial_cut.md#7-many-long-cycles-even-after-arbitrary-damage) supplies at least p^(1-epsilon_0) actual disjoint cycles of length at least p^(delta_0), after a prescribed deletion of at most p^(1-epsilon_0) sites including both actual ports. Each cycle has length at most 2p by two disjoint approaches from those ports and the longer arc, as in Pass 515. Some doubling length shell therefore contains k=Omega(p^(1-epsilon_0)/log(2p)) of these cycles, all lengths in [T,2T], T>=p^(delta_0)/2. They are genuine cycles of the original body disjoint from X.

Take an arbitrary maximal target packing in the same body minus X at threshold L=ceil(p^delta), with small fixed delta>0, and put D=floor(p^(delta_0/2)). Choose delta small enough that d delta<delta_0/4 and delta<delta_0/2. Then K=O(p^(d delta) log p) since the original simple paths have lengths O(p^2). For any fixed epsilon>epsilon_0, if |X|<=p^(1-epsilon), the absorption conditions for (8) hold at large p. Thus there is the actual alternative:

* at least k T/(4D) distinct **physical shared vertices** of these source and target rim banks; or
* at least k/128 genuinely private long returns to the target rims with distinct real tips and length at least D, with total charged actual source arc length Omega(kT).

The latter returns need not connect each separate donor cycle to the same target rim; the crossing repair is what makes their privacy valid despite such different endpoints. This is a contact-or-return-mass theorem across growing physical thresholds, not just the global existence of a large lower-threshold packing.

A further quota choice b=floor(p^nu) with d delta+nu<delta_0/2 (A fixed) is permitted by (2). In the singleton construction the returned passages then carry actual independent changes of magnitude at least floor(b/4) and both donor choices have cost at least floor(b/8). If necessary use a smaller growing threshold D for comparison tests that require **both** variants to be long. In the multiple-contact construction a single chosen arc need not yield such an independent change; (7),(8) do not silently give that property to every return.

This applies independently within each of the genuine private raw descendants of Passes 512–515. Their own largest logical openings need not retain the original bipartite core; all the parity repair and arc selection in this pass operate on their actual physical cycles.

## 6. Local exchange consequence: the target-bin forest is the remaining obstruction

Suppose the target packing is chosen to maximize **total order** over cycles of lengths at least L in G-X. Use the selected family from (7), or indeed any private returns with distinct tips and length at least D>=L. Place an arbitrary family of pairwise vertex-disjoint real bins (contiguous subpaths, allowing one site) on the target cycles containing all the selected tips. Write V for their total physical width in edges. Form the multigraph on bins with the real returns as edges; loops are allowed when the two distinct tips lie in the same bin.

The [localized perimeter exchange](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/localized_perimeter_prices.md#preserving-every-exterior-gap-at-once) states for every even edge subset that the sum of its actual return prices is at most the aggregate width of the occupied bins: choose actual alternating target arcs to retain every exterior gap, then join the true returns into disjoint cycles each of length at least L. The hypothesis of distinct tips is now genuinely satisfied even for the difficult source singleton flows. Since rho_e<=price_e, the same inequality holds for their charges. In a uniform binary even edge subset every nonbridge occurs with probability one half by toggling an actual multigraph cycle. Therefore

    sum_(e nonbridge) rho_e <= 2 V.                         (9)

Bridges form a forest after deleting the other edges; there are fewer than the number of occupied bins (except in the trivial empty case), and if source shell U bounds the charges their entire charge is at most 2U times that forest-edge count.

Taking one bin per touched target rim, and ignoring at most one unit of width per rim, we also get (9) with V bounded by the total physical order of just the touched rims. Thus in the low-overlap case (8), the actual return charge cannot all disappear among a small set of target windows: either a positive fraction of the source mass is paid by their aggregate real width, or the true projected bridge forest contains Omega(m'/U) edges. For U<=2T that means Omega(k) distinct occupied bins. This is a precise new geometric alternative on which to apply later real rim comparisons; it is not a claim that the target packing's total order was formerly bounded (a maximum-order packing could always simply have used the original long source cycles).

One may instead use the all-scale score optimizer of [Mabel](https://github.com/EvanDashRust/Conjecture-Killers/blob/48b9a7dd9c584d3ac309c61fe7200df3c2f5de1d/Research/Erdos64/work/astra63/all_scale_perimeter_links.md), with strict positive threshold when adding a disjoint cycle and D at least eight times that optimizer's lower length scale. Taking whole touched rims (not arbitrary small bins), every even subset yields replacement cycles containing a return of length at least D and hence score at least half its length. The nonbridge charge is then at most four times the total touched-rim order. A split into many cycles can pay extra penalty, so one must not transplant the stronger bin-width inequality unchanged to this score optimizer.

The remaining bridge forest and repeated-rim structure are real obstacles. Selecting a large family of long return paths does not mean they can all be used in one cycle; (9) deliberately treats only valid even edge subsets. The new step is rather that a mass comparison or a forest obstruction can now be formulated on genuinely private physical returns (including the crossed singleton case), instead of on a collection of approach paths that may silently re-use whole source rims.

## 7. Concurrent finite work of Mabel

Mabel's [commit 770c28c](https://github.com/EvanDashRust/Conjecture-Killers/commit/770c28cf14c46ac7bba259fa267055b6ec6d668c) contains separate finite-comparison advances: [bipartite gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/770c28cf14c46ac7bba259fa267055b6ec6d668c/Research/Erdos64/work/astra63/finite_bipartite_gap.md), [quadratic interpolation](https://github.com/EvanDashRust/Conjecture-Killers/blob/770c28cf14c46ac7bba259fa267055b6ec6d668c/Research/Erdos64/work/astra63/quadratic_interpolation.md), and [forced two-defect projections](https://github.com/EvanDashRust/Conjecture-Killers/blob/770c28cf14c46ac7bba259fa267055b6ec6d668c/Research/Erdos64/work/astra63/forced_two_defects.md). The ordinary bipartite one-defect lower screen is 128, independent of the reported outside unrestricted order-71 computation. I independently enumerated the numerical conditions (3) of her bipartite-gap table and obtained exactly 128,128,126,125,123,123,122,120 for total degree deficits 0 through 7. These are necessary arithmetic minima, not actual graph fits or independent proof of the incidence theorem.

The new quadratic interpolation provides a polynomial tradeoff in maximum-cut slack and high-degree excess in the at-most-two-bivalent minimum, including local label-space bounds on clean branch sets. Its strict two-free comparison cannot be presumed at the unrestricted minimum N. The forced two-defect projections are a valid alternative to be studied at a tight one-free boundary, not a contradiction to N. The separate [Devine transfer audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/770c28cf14c46ac7bba259fa267055b6ec6d668c/Research/Erdos64/work/astra63/devine_transfer.md) discusses the reported external order-71 certificate and the conditional 3-connectivity transfer through 79; the external certificate has not been replayed in this pass. None of these finite checks produces an absolute global vertex ceiling, and the main work here remains the physical scale/return route.

### Concurrent no-log upgrade and extension to low-excess terminal paths

Mabel's [commit 2a41d47](https://github.com/EvanDashRust/Conjecture-Killers/commit/2a41d47f89088bc97a25ca0124c828bea404258f) arrived during this pass. Its [simultaneous local path cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a41d47f89088bc97a25ca0124c828bea404258f/Research/Erdos64/work/astra63/local_path_cut.md) strengthens Pass 515, removing the ambient J by a self-bounding projection count. It also supplies simultaneous genuine price intervals on arbitrary prescribed terminal paths, preserving the original disjoint supports.

In particular **throughout §§1–6 one can now take K=C L^C, without the global logarithm J**, by applying her local inequality (4) to closed cycle banks. For clarity, the self-bounding step uses a maximum projection ratio mu over enlarged label sets and disjoint power paths. If provisional pricing costs P(L) mu(s+k), on a maximizing k=mu s family at most k/4 high-price paths beyond T=16 P(L)mu/eta+4 have nonnegative signed cost. Remaining high-cost paths of negative signed cost form a forest by independent physical interval sums around any projected cycle. The O(log T) per-price terms imply 3mu/4<=1+2 log_2 T and hence mu=O(log L). This is the right comparison class, even without 2-connectivity of the local subgraph, and I reviewed this absorption and the local replacement argument. The inherited chain pricing remains a written dependency.

There is a further weighted quota consequence with **source paths instead of source cycles**, particularly the longest terminal paths in the low-excess raw bodies found by the private rigid descent. Let the sources be vertex-disjoint actual paths, each of length s_i>=T, with their actual terminal-menu excess at most eta s_i/2 in the full graph, or in the simultaneous protected sense specified in local_path_cut.md §3. Use the same quota network as §1 (with whatever actual protected X' and target transversal W' make the residual components low-circumference), and allow physical transit through other source paths. Omit the cut source quotas from the source list rather than deleting their vertices. With I_0,k_0 as before and U the uncut sources, Mabel's local inequality (4) gives, after dividing by the fixed eta/2 and absorbing constants,

    sum_(i in U) s_i <= B'(L) [ |X'| + A(t-bk_0) + |U| ].

Consequently T>=2B'(L)(Ab+1) suffices for total unserved source-path length <=2B'(L)|X'|. The same forward cut saturation proves that only uncut sources can be unserved. In particular a very large low-excess raw terminal path cannot be missed by a small-cut packing-access network even if the surrounding graph contains numerous large components with no accessible route. These are actual approaches to the specified source path, not necessarily private alternatives between its two fixed terminals. The cycle-arc crossing repair of §§2–3 is **only for actual source cycles**, not for this open path variant.

Mabel's local-path theorem also yields the following direct price upgrade for a selected bank of genuine returns in the unoccupied part of a physical packing. Let H=X union W and let their actual starting lengths be r_i, counting the two outer edges. They have disjoint open interiors. Her endpoint-path version applies and provides simultaneously available actual intervals with signed cost at most -eta r_i+e_i, sum e_i<=B(L)(|H|+#returns). Thus the total original length of those not supplying a positive excess at least eta r_i/2 is at most (2/eta)B(L)(|H|+#returns). This statement does not absorb the actual packed mass |W| automatically; it is useful where a physical local cut with fewer real labels is established or the return bill dominates the available boundary payment. It cannot be turned into a pointwise surplus on every long return.

Her same new commit also gives [unrestricted bin pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a41d47f89088bc97a25ca0124c828bea404258f/Research/Erdos64/work/astra63/unrestricted_bins.md), [sparse arm labels](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a41d47f89088bc97a25ca0124c828bea404258f/Research/Erdos64/work/astra63/sparse_arm_labels.md), and [bare light contacts](https://github.com/EvanDashRust/Conjecture-Killers/blob/2a41d47f89088bc97a25ca0124c828bea404258f/Research/Erdos64/work/astra63/bare_light_contacts.md). They remove raw V/W from significant light-pair logical pruning, charging sparse long active ears and their repeated actual labels, and isolate the remaining bare and expensive contacts at a small bank of literal rim sites. They do not make the physical packing projection automatically a logical opening with bounded shifts. The singleton crossing repair here is complementary; the connected logical heavy-bin problem and paired actual targets remain to be paid. The concurrent older cone-capacity / positive-hub-fan restrictions predate her stronger nearly-linear pricing, and are not needed by the present theorem.

## Reproducibility

[Controls](Pass-516-controls.js) · [Receipt](Pass-516-controls.txt). The synthetic singleton layouts include vertex-disjoint paths crossing several source cycles, first-other/last-own trimming, weighted color choice, consecutive receiver pairings including odd suffixes, and actual private simple returns with real edges. Additional independent controls enumerate rotated arc matching and distinct real donor-start positions, and verify the weighted cut arithmetic and the numerical bipartite table. They do not assert that the synthetic source graphs are dyadic-free or reprove Mabel's earlier polynomial cut and incidence theorems.

No unrestricted proof, counterexample, numerical global vertex ceiling or new Lean closure is claimed.
