# Pass 330 — Effective weighted radius bound and a multi-path supply at arbitrary degree

28 December 2026 UTC. **Written finite reduction, with independent controls.** This pass proves a new local transfer needed by the degree-free regional certificate of [Pass 329](Pass-329.md): bounded *logical* distance to a small boundary forces bounded total logical order relative to that boundary, even when the complete physical slots have arbitrarily large passage lengths and orders. The price of an edge is not bounded by its logical distance. The essential point is to first pay for expensive short routes by a forest on actual exterior labels, *before* using a physical bounded-radius theorem. A finite, multi-threshold degree histogram certificate controls the neighborhoods of that forest's interiors without charging the degree of a high hub.

At sparse damage this yields arbitrarily many disjoint long logical paths with fixed bounded **real** slot prices for each fixed requested length. It strengthens the localized fixed-data strategy, but does not turn a family of paths into an optimal family of projecting cycles or single fixed-end longest path. The full regional certificate termination and the unrestricted upper ceiling are still open. No numerical radius program or global certificate has been evaluated.

## 1. Physical comparison conventions and weighted radius statement

Let the simple logical graph X on n sites have actual private slots of the physical two-port/series model of [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/general_pole_geometry.md). Bare slots are unit physical edges. A real nonbare slot is a full side with its physical interiors private and no more than two contact edges at either anchor. All selected physical expansions together are simple, dyadic-free and of physical order below the one-defect minimum N. In particular every logical subgraph is 2-degenerate by restoring all its complete slots, and the total logical degree is at most 4n. An incoming virtual marker, if any, is absent. No weight or edge is assigned to it.

Partition the anchors into U and S. Every physical site except anchors in S has its full star and degree at least three. Every anchor in U is at logical distance at most the fixed positive integer r from S using real slots. S need not have bounded degree, and need not consist of a separator of size two. Fix rational Λ>=1 and assume the actual circuit mean

    sum_(e in C) p_e <= Λ |C|                         (1)

on every logical simple circuit, with p_e the maximum actual passage length of the slot. The proof requires no interval/adjustability condition beyond the physical slot model and (1). The threshold of the fixed-slot interval law or the signed cost hypothesis both supply this mean. Slots incident to S may be arbitrarily large and may be bridges. The order comparison is for the *physical* graph, not just its logical vertices.

**Weighted radius theorem.** Under the previously written physical bounded-radius law [radius_N](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/radius_N.md) and its cited marked-law inputs, there is a computable constant C_(r,Λ) such that

    n <= C_(r,Λ) |S|.                                (2)

We give the finite reduction and specify the computable unweighted-radius and degree-tail certificates needed to produce this constant. In particular no prior degree cap or inequality whose constants must be chosen after their own feedback is used. If r=0 the conclusion is trivially n=|S|. We take X nonempty and S nonempty; all nontrivial graphs with the distance condition have S nonempty.

## 2. Every expensive slot has a short route between actual hubs

Take any set Y of logical vertices containing S. Write F=X−Y. Every anchor outside Y is originally within logical distance r of Y, stopping the old route at its first Y hit. Fix a real edge e=xy with at least one endpoint outside Y.

**No side without a hub.** For either endpoint x outside Y there is an x-to-Y path in X−e, trimmed at its first Y site. Otherwise the component of x in X−e contains no hub and has only the one real logical edge e to its complement. Restore all internal real slots in that component and omit e entirely. Since S is off the component, all original physical stars remain full except at x, which loses at most two incident edges. Its old degree was at least three. Its new degree is at least one; if it is one, prune x, leaving at most its former neighbor bivalent. If its degree is at least two, it is the only possible bivalent. The surviving graph is nonempty: before pruning the side with a low-degree x and all other degrees at least three cannot consist of only x or one other site. This would give a smaller one-defect witness below N. Thus the alternative path exists. For an endpoint already in Y take the trivial path.

**Distance in X−e.** For any endpoint x outside Y, assume a shortest x-to-Y route avoiding e has length greater than 2r+1. Take a vertex v at distance r+1 along this route from x. In X−e its distance to x is r+1 and its distance to Y is greater than r, by shortestness. In X it has a path of length <=r to Y. Such a path cannot avoid e. It cannot use e from x to y, because reaching x before that use costs at least r+1. It cannot use e from y to x, because after reaching x it still needs an x-to-Y route avoiding e, of length greater than 2r+1. Contradiction. Thus each endpoint admits an avoiding route of length <=2r+1 (or trivial at Y).

Choose these two routes. If they meet, their first common point along one route and the corresponding prefix of the other give a simple x,y detour off e. Appending e gives a logical circuit of at most 4r+3 edges; a common Y label is included in this case. Otherwise the two routes have different actual Y endpoints and together with e give a simple logical Y-to-Y path of at most 4r+3 edges with all interior sites outside Y.

Set

    k=4r+3,  P=ceil(Λ(4r+4)).

If p_e>P, the circuit alternative is forbidden by (1) since the single price p_e exceeds Λ times its whole length. The other alternative is an **over-mean** actual short Y-to-Y path: the sum of its slot maxima exceeds Λ times its logical length. The entire path can be realized with maximum passages, since the selected slots have private interiors. No comparison merges its exterior labels.

For a maximal family of such over-mean paths with disjoint logical interiors outside Y (allow actual Y endpoints to repeat), their projected pair graph is a forest. Two paths with the same unordered endpoint pair would give a logical simple circuit violating (1) by summing the two strict inequalities. A projected simple cycle of length >=3 similarly lifts to a logical simple circuit with sum of maxima greater than Λ times its length. Thus there are fewer than |Y| paths. Let T be their union of **interior logical sites**. Then |T|<=k|Y|. Every slot of maximum price >P incident to an anchor outside Y has such a witness path containing the slot, so that path must meet T internally, by maximality. All its endpoints outside Y lie within distance k of T in F (the route up to T avoids Y). Consequently

    all low endpoints of all expensive slots belong to N_F^k[T],
    |T| <= k |Y|.                                   (3)

This pays the high prices at arbitrary degrees without identifying any two actual labels or charging their incidences. It is crucial that a one-slot cut can cost at most two incidences at its one surviving anchor; the side argument does not generalize merely from positive abstract lengths. The witness paths use the full circuit estimate on the actual slots, not on a weighted quotient with artificially shortened joins.

## 3. An effective degree-tail certificate for a small neighborhood of T

The following elementary finite certificate replaces a slowly growing degree threshold by a computable finite list. For positive integers k,c and rational 0<ε<1, there is a computable rational σ_0>0 with the following property. In any graph of total degree <=4n on n sites, and any initial S with |S|<=σ_0 n, choose Y=S∪{v:d_X(v)>D} for a suitable integer D. In F=X−Y, every T of size <=c|Y| has |N_F^k[T]|<=ε n. Also |Y|<=ε n. Here D can be selected from a fixed finite list depending only on k,c,ε. This statements concerns logical neighborhoods, irrespective of the physical sizes of the slots.

A list consists of D and positive integer thresholds b_0,...,b_(k−1) each <=D. Define backward rational budgets a_k=ε and a_j=a_(j+1)/[4(b_j+1)]. Accept a list with the numerical condition

    4c/(D+1) <= a_0/4

and the following histogram tests:

    sum_(b_j<d<=D) d p_d <= a_(j+1)/4   (0<=j<k),    (4)

where p_d is the proportion of all X vertices of degree d. If a list passes, use |S|/n<=a_0/(4c). By Markov counting, |Y|/n<=a_0/(2c). Thus |T|/n<=a_0/2. For every set V in F, the size of its closed neighborhood in F, divided by n, is at most

    (b+1)|V|/n + sum_(b<d<=D) d p_d.

Apply this at successive thresholds b_j. From |V|/n<=a_j the next bound is <=a_(j+1)/2. Induction proves the required k-radius statement and |Y|<=εn. The tests are uniform over the actual set T, which can be chosen only after the hubs are selected.

Here is an explicit terminating search for a winning finite list. At M enumerate all possible lists with D<=M satisfying the numerical condition. The possible degree histograms through M lie in the compact rational polytope

    p_d>=0,  sum_(d=0..M) p_d <=1,
    sum_(d=0..M) d p_d + (M+1)(1−sum p_d) <=4.

Test if the union of the passing regions (4) of those lists covers this polytope. This is decidable by finite rational feasibility: for each choice of a failed inequality in each list, maximize a shared nonnegative slack on their strict complements; an uncovered point exists exactly when a strictly positive common slack is feasible in at least one such selection. If there are no lists, the round fails. At a successful round return σ_0=min a_0/(4c) over the numerical lists. A finite optimum or a rational dual can be checked independently. This is not an appeal to an unknown rate in a graph limit.

For termination, otherwise take one uncovered histogram at each M, extending its tail to degree M+1. They have mean <=4. By diagonal convergence and Markov tightness there is a probability histogram p_d with finite first moment <=4. Work backwards from a_k=ε: choose each b_j sufficiently high that the **entire** tail sum above b_j for the limiting histogram is <a_(j+1)/8, then define a_j. Finally take D beyond these thresholds and so large that the numerical condition holds. At this fixed finite list all truncated tails succeed with strict margin in the limiting histogram, hence also in every sufficiently late uncovered histogram, contradiction. This proves termination of the rational covering search using only finite first moments, not additional graph geometry.

This is an effective form of the neighborhood-control part of [Mabel's degree cutoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/apex_limit.md#choosing-the-thresholds). Choosing just one degree cap and bounding the neighborhood by that degree to the k-th power would not suffice: the size of T itself depends on the number of removed hubs.

## 4. Effective physical radius coefficient

For completeness, the original physical radius theorem states non-effective constants. Its specific marked-law contradiction can be converted to a finite rational program just as in Mabel's [boundary certificate](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/boundary_certificate.md), but with the expansion and tail rows replaced by a *fixed radius-to-mark row*. This uses the written radius_N proof of the impossibility of the marked law; that proof and its geometric inputs are not independently replayed here.

Fix the desired physical radius t>=1. For physical graphs below N, 2-degeneracy gives total degree <=4 times order. Any private-interior family of power-price paths between distinct vertices of a hub set has at most twice the number of hubs: the projected simple graph is dyadic-free (repeated pairs or a projected dyadic give a physical dyadic) and any of its minimum-degree-three subgraphs would be a witness of order below N. Equivalently no graph comparison beyond the finite test cutoff is needed in the ball program except these two sparsity conditions. This is the A=2 input of the boundary program.

For integers M>=max(3,t+1), construct exactly the shared histogram and bounded-degree R-ball table program of boundary_certificate with R=M, using all cutoffs 3<=d<=M, with the following rows.

* Common variables σ,c_3,...,c_M, σ_d=1−sum_(3<=j<=d)c_j, 0<=σ_d−σ<=4/(d+1), sum j c_j<=4. Normalize masses by the full physical order. The cutoff-d tables on degree<=d graphs have total mass 1−σ_d, same c_j in every cutoff, and decorations for original degree j, missing-incidence mark, and a Boolean flag for each power p in [2,M+2].
* Keep the original boundary program's row 1 (dyadic avoidance and local degree/mark consistency), row 2 (the marked-path flags), row 3 (no witness through order M after deletion of at most one witness vertex embeds in the ball), and the full decorated mass transports of row 6. The flag root mass is at most 2(p−1)σ_d per power. Use the same finite enumeration and rational coefficients.
* Instead of its rows 4 and 5, require that the root is within ordinary distance at most t−1 of some marked site in its retained ball. Since M>=t+1 this is a finite type test. One can require the same of every site of depth <=M−t; these tests too are legitimate.

A physical graph with boundary B, degree >=3 off B and every site off B within t of B gives a feasible point by taking σ=|B|/|G|, hubs Y_d=B∪{degree>d}, and the actual residual decorated balls, provided the finite comparison tests through M are licensed. For the radius row follow any short route to B and stop just before its first Y_d hit. The other rows are the same finite accounting: at each power choose a maximal family of private paths into Y_d and flag their interior vertices. If a marked path avoids the flags, append the actual hub incidences; equal labels give a physical dyadic and different labels extend the packing. Price two handles multiple missing incidences. No virtual hub is identified in the finite comparison.

Test the system with σ=0 and increase M until infeasible. The two-limit argument of boundary_certificate proves termination for this substituted row as follows. If feasible along M→∞, take a common limiting degree histogram c_j with summable j c_j. At each fixed d normalize the table by its mass m_d=sum_(j<=d)c_j and take consistent local ball limits. Fixed local constraints and mass transports give a degree-bounded unimodular marked flagged law. Now d→∞: m_d→1, original degrees are uniformly integrable because their common tails are bounded by 2 sum_(j>B) j c_j eventually. Consequently finite balls have tight size; the neighborhood of a rare flag has probability tending to zero, by mass transport followed by degree truncation. Unimodularity passes by restricting both endpoint balls to bounded sizes before taking the limit. In the final law all fixed flags vanish, so every vertex has degree at least three counting its single Boolean mark, and adjoining one common apex to those marks creates no dyadic. All finite one-defect-after-one-deletion comparison tests pass. Every vertex is within t−1 of a mark (local radius row passes, then use mass transport to impose it throughout the root component). These are precisely the impossible marked laws in [radius_N](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/radius_N.md#the-common-marked-limit), including its finite-group induction and final change-gcd exclusion. For t=1 the same law places a mark at every site. No assumption that an infinite graph is a local limit beyond the constructed laws is needed.

At the first infeasible M with σ=0, free σ and minimize it on the compact rational polytope. The point with σ=1 and all other masses zero is feasible. The minimum δ>0 is rational and its certificate is finite. Set C_t=ceil(1/δ) and k_t=M. Then any such physical graph passing the finite tests has **total** size <=C_t |B|. In the actual below-N setting if |G|>=k_t, then k_t<N and no one-defect witnesses through k_t exist anywhere, so the comparison rows hold. Smaller physical graphs satisfy the bound with C_t enlarged to max(C_t,k_t) when B is nonempty. This establishes computability under the named marked-law proof, not an evaluated LP. It is a finite certificate description of the original radius theorem in the comparison class needed here; the expansion row of the unrelated boundary theorem is not required.

## 5. Completing the weighted radius implication

With r,Λ fixed take k,P from Section 2. The complete order of a slot of maximum price <=P is bounded by the actual body/DFS estimate [Pass 325](Pass-325.md#transfer-from-longest-terminal-price-to-block-order), for example K_P=P[U(P)+2]+2 as in Pass 329. Define the physical radius

    t=r P+K_P.

Use the physical-radius coefficient C_t and finite test cutoff k_t of Section 4. Choose ε=1/(8 C_t) (enlarge C_t to at least one). Run the degree-tail covering search of Section 3 with these k, c=k, ε. It gives a σ_0. Suppose |S|<=σ_0 n and n>=k_t.

Select its hub set Y, then the actual expensive-route packing of Section 2. The union of all low endpoints of expensive slots lies in N_F^k[T], of size <=εn; |Y|<=εn. Omit the expensive slots entirely, including their physical interiors. Retain all anchors and restore all cheap slots completely, except slots between two hubs may also be omitted. Mark the anchor set B=Y together with every low endpoint of an omitted expensive slot. Thus |B|<=2εn. All *other* physical vertices retain full degree at least three: loss of even one incidence at an anchor is recorded; private interiors of retained slots are complete. No interior of an omitted slot is claimed to be retained at full degree.

For an anchor outside B follow an old logical path of length <=r to S. Stop on first hitting B. If an expensive slot would be used, its preceding anchor is already B; all prior slots are cheap. This gives a genuine physical path of length <=rP to B. Any nonanchor in a retained cheap slot can first reach an anchor inside that slot in <=K_P additional steps. Therefore every physical vertex outside B lies within distance t of B. The retained physical graph is below N, hence passes the finite tests as its original order is at least n>=k_t. It contains all n anchors. Section 4 now gives

    n <= |physical retained graph| <= C_t |B|
      <= 2ε C_t n = n/4,

contradiction. For n<k_t simply use S nonempty and n<=k_t|S|. Hence a computable coefficient for (2) is

    C_(r,Λ)=max(k_t,ceil(1/σ_0)).

The order of choosing constants is important: first r and Λ; then P and K_P; then physical radius t; then its coefficient; then the degree histogram cutoff and error budget. We have not tried to choose an arbitrary large price cutoff and pay the resulting physical radius constant after seeing it. The price P is forced from short actual routes, independently of any unknown hub degree or graph size.

## 6. A finite multi-path supply for the localized torso problem

Return to the partial rigid logical skeleton F with n anchors, marked set Z of size d>=3 covering all missing incidences, actual full expansion below N and circuit mean Λ. Each component has a marked site: otherwise restoring it gives an actual full minimum-degree-three graph below N. Alternatively use the original three-neighbor property and padding from Pass 329.

Fix an integer l>=2 and a desired positive number h of disjoint paths. Use the new weighted radius coefficient C_(l,Λ) for this r=l. Put

    J_l=ceil(max(1,8Λ C_(l,Λ))).

Omit bridges and nonbridge slots of maximum price exceeding J_l from F. As in Pass 329 there are at most 2d bridges, and the number of other omitted slots is at most 2Λ n/J_l by the cycle-space average. Include Z and both endpoints of every omission in S_0, so |S_0|<=5d+4Λn/J_l.

Take a maximal disjoint family of paths on exactly l original logical sites **in the cheap graph off S_0**. Suppose it has fewer than h members, and adjoin their anchors to S_0 to form S, so |S|<=5d+4Λn/J_l+lh. Each component of F−S consists entirely of cheap links, since all endpoints of omitted slots lie in S_0. No such component has a simple path on l vertices. Every component sees S (components of F meet Z already), so every remaining anchor is within logical distance l of S. Use the weighted radius theorem on the **original** complete physical model, not on a purported full-star graph neglecting the omitted slots. Every anchor outside S has full original stars; all losses are covered by S. It follows that

    n <= C_(l,Λ) [5d + 4Λn/J_l + lh]
      <= C_(l,Λ)(5d+lh) + n/2,

hence

    n > 2 C_(l,Λ)(5d+lh)

forces h disjoint logical paths on l vertices off S_0, whose chosen physical passages each have length at most J_l. Their full physical supports are disjoint because both logical vertex sets and slot interiors are private. No maximum degree assumption or ratio of maximum price to physical slot order is made. The cutoff J_l is chosen **after** computing the weighted radius coefficient, which depends on l and Λ but not on J_l. Thus there is no price/radius feedback in this multi-path supply.

In particular in a growing abstract regional class with d=o(n) and fixed Λ, take h=d (or h=d+1) and for every fixed l obtain h such disjoint paths, with a price cap depending on l alone. The total logical path mass can dominate d by any prescribed factor. This is the analogue of the first path-packing step in the [unweighted embedded loss proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/embedded_loss.md#proof), now with honest physical prices in arbitrary-degree slots.

**Remaining transfer.** It does not prove such paths form a single optimal fixed-end path or are on a family of disjoint projecting cycles. Maximizing *physical* path length over all slots might choose a very expensive link in place of many logical sites; blindly asserting logical and physical mass comparable for paths from the circuit-only mean (1) would be wrong. And the fixed price cap J_l can grow with l. The full-atom growing law of Mabel uses an actual longest projecting cycle opened at a least-price slot to get both comparability and longestness. A multiple-track extension, or a direct finite certificate for that precise remaining case, is still needed before the arbitrary-degree local-loss termination of Pass 329 can be claimed. This pass supplies the radius/multi-path ingredient rather than asserting that extension.

## 7. Independent controls and status

[Pass330Control.js](Pass330Control.js), [receipt](Pass330Control.json) independently check 2,500 synthetic graphs, 49,292 endpoint detours after one deletion, 12,840 short-cycle cases and 36,452 distinct-hub returns; 10,258 projected forest-cycle arithmetic tests, 4,000 degree-tail neighborhood bounds and 4,000 backward-charge propagations. They check the new finite route and accounting statements, not existence of the enormous coefficient outputs or the original radius marked-law argument. No new Lean certification.

Mabel advanced during this pass to [9b8ee66](https://github.com/EvanDashRust/Conjecture-Killers/commit/9b8ee66f335c1dc1b82b29cd6f1cc341fa740001). Her [power rails](https://github.com/EvanDashRust/Conjecture-Killers/blob/9b8ee66f335c1dc1b82b29cd6f1cc341fa740001/Research/Erdos64/work/astra63/power_rails.md) prove a written linear lower bound on actual two-rail path-spectrum cardinality from private joins of arbitrary unequal power prices. The key non-equality follows from forbidden dyadic cycles even when one rail foot repeats. The [grouped extension](https://github.com/EvanDashRust/Conjecture-Killers/blob/9b8ee66f335c1dc1b82b29cd6f1cc341fa740001/Research/Erdos64/work/astra63/shared_power_rails.md) allows shared internal support at one common Y site under a literal tree distance condition, and obtains a linear cap on feet in genuinely full-arm stars in terms of the saving count. The [volume spectrum theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9b8ee66f335c1dc1b82b29cd6f1cc341fa740001/Research/Erdos64/work/astra63/volume_spectrum.md) gives written m<=1+3z+C H(k−1)+C n/H, hence k−1=Ω((m−1−3z)_+^2/n) for a longest fixed-end physical path; in the volume-linear case this is a linear spectrum count without degree bound. I checked the power non-equality, the marked-position sumset/diameter deduction and scope of the full-star comparison; I have not independently replayed the two-rail selection proof or its controls in full. These strengthen spectrum **supply**, not a uniform upper count of odd parts through q or an exact hit. The arbitrary-price rail theorem is relevant to the new multiple-path supply because its first statement does not need the paths to be longest. A further step must provide actual private power joins between the selected paths, or a suitable longest-path-preserving grouped model. The unconditional ceiling is still open.

Start main 431f82f, Mabel be10d47 (end 9b8ee66), Clarence 83e9975 and Eastern 55ced8d unchanged. The degree-free radius transfer is a separate usable finite lemma.
