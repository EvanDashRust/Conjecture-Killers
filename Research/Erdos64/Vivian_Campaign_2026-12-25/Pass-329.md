# Pass 329 — Degree-free finite extraction and an explicit certificate cutoff

28 December 2026 UTC. **Finite arithmetic completion of a written geometric reduction, with independent controls.** [Pass 328](Pass-328.md) gave a bounded-region extraction at bounded logical degree. Here the fixed-circuit-cost extraction works at **arbitrary logical degree**, without even using the unevaluated embedded-loss coefficient. This effectivizes the weighted minimal-region portion of Mabel's [weighted patch proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/weighted_patch.md), retaining its stable-modulus and spoke inputs, and gives a concrete bound for each round of an arbitrary-degree finite certificate search. In particular all the discarded high-degree incidences are accounted for by **actual label sets**, not by a maximum degree assumption.

An empty round of the proposed search would prove a numerical size cutoff for the fixed-data branch without an oracle for N. Unlike the bounded-degree search in Pass 328, termination of the unrestricted-degree outer search has *not* been established: it requires a localized arbitrary-degree fixed-data loss theorem, not just the full-atom growing theorem. The search is not evaluated. The general price-threshold feedback and unrestricted vertex ceiling are still open.

## 1. Starting graphs and an initial fixed price cap

Use the physical private-slot model at order below the one-defect minimum N. A simple rigid logical torso R is 3-connected, with its real opening marker omitted. More generally retain a subgraph F of its logical sites and slots, declaring all sites that lose a logical incidence as damaged. Let n count the retained logical sites, d the damaged ones, and include at least three marks by padding. At every unmarked site the full original logical star and the real slot expansions at those incidences are retained. The physical graph is dyadic-free and below N. The one-defect comparison and the distinction of the virtual marker are as in [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/general_pole_geometry.md).

Assume just the hereditary actual circuit cost

    sum_(e in C) p_e <= Λ |C|,                         (1)

where p_e is the maximum through price of complete real slot e. This follows at fixed interval data J_slot,δ_slot with Λ=J_slot(1+1/δ_slot) or fixed signed cost η,K0 with Λ=1+(1+K0)/η, as in Pass 328. All retained logical subgraphs are 2-degenerate: a nonempty minimum-degree-three subgraph could otherwise restore its entire slots to obtain a smaller full physical witness. No virtual parent edge is used.

Choose an integer s>=65536 with s^3>=16Λ, and put

    θ=s^(-5),   J=s^8,   d<=θ n/20.                   (2)

There are at most 2d bridges in F by the contracted bridge forest: every node of forest degree at most two contains a damaged site, since otherwise its corresponding logical side would have at most two cut edges in the original 3-connected torso. All omitted original incidences (including the marker) are covered by d. Branching nodes number at most the leaves. A component as a whole without any damage similarly contradicts the original connectivity; padding prevents a small-complement exception. The same proof applies to a subset of logical sites. Thus the number of newly damaged anchor sites on omitting all bridges is at most 4d.

Over the nonbridge edges, sum (1) on the simple cycles in a decomposition of a uniform even subgraph. Every nonbridge is selected with probability 1/2, by toggling a cycle through it, hence the total of their p_e is at most 2Λn (the logical edge bound). Omit every nonbridge slot of maximum exceeding J. There are at most 2Λn/J such edges. Restore all other slots completely. The resulting physical graph X contains all n original anchors, including isolated ones. Mark the initial damaged anchors and both ends of every omitted slot. The number of marked sites is

    |Z| <= 5d + 4Λ n/J <= θ n/2.                     (3)

Every unmarked physical site has degree at least three. There is no maximum-degree estimate at the marked anchors. Entire omitted slots are absent, not shortened to edges.

Each retained slot has at most J children of maximum terminal length <=J and their maximum terminal lengths sum to <=J. By [Pass 325's price-to-order bound](Pass-325.md#transfer-from-longest-terminal-price-to-block-order) we can use the finite number

    K=J[U(J)+2]+2

as an upper bound on complete physical slot order including its anchors; increase to at least four. Here U(J) is the DFS product bound there, or the explicit bound from the earlier licensed price-to-order theorem. We also have the much smaller bound 8J^2 on the edge length of every simple path inside one slot, by the terminal-cycle/Dirac argument in [weighted_patch](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/weighted_patch.md#logical-weight-and-the-price-cutoff). Each child with maximum terminal length b has circumference <=2b by linking the ports disjointly to a cycle, hence simple path length <=4b^2. The successive block interfaces in a series are physical cuts; a simple path cannot leave a child and re-enter it within that slot. Summing squares and counting the <=J positive joins gives the stated generous cap. We use path lengths, not log(K), in the exterior return argument.

## 2. Minimal weighted region and its expansion

For a subset W of X let m(W) be its number of original logical anchors, and let c(W) count all physical sites in W which are in Z or miss any X incidence within W. Minimize W by inclusion among nonempty sets with m=m(W)>0 and

    c(W) <= g(m)= θ m + m/[s log_2(2m)].               (4)

Existence follows from (3). Work with its induced physical graph. It is connected: if there are multiple components containing anchors, one qualifies since the sum of g at their original counts is at least g of the sum. Components of zero original count cannot be necessary. Every component of W with the original anchors removed belongs to a single retained original slot and sees both its anchors. Indeed if such a component has at most one retained anchor neighbor and has a charged site, dropping it loses at least one charge and creates at most one new charge. If it has no charged site all its physical stars are full; it with its sole possible neighbor, pruning a leaf neighbor when necessary, is a smaller one-defect comparison. The order license remains actual. Thus no such component remains. This argument also allows several components of a slot.

Since the original logical graph is 2-degenerate, |W|<= (1+2K)m. For a partition of W into S and its complement, choose S to be the smaller side by physical order and write x=|S|, y=|∂_W S|, u=m(S), v=m−u. Put C=1+3K. Each side, with a original anchors, has size at most C(a+y): slot interiors with both original endpoints in the side or among original boundary sites cost at most 2K(a+y), counting each slot once by logical degeneracy. Any other fragment meeting the side can be charged to a nonoriginal boundary site of its own original slot. To see this for the larger side, enter that side from the other endpoint through the connected interior fragment before hitting its retained interior vertex. The first crossing that enters the larger side must be a nonoriginal vertex (the path within the fragment does not use the other anchor). For the smaller side, reverse this reasoning from an interior site towards the endpoint outside the side and its original boundary sites. A single nonoriginal boundary site belongs to just one original slot. This proves the bound on both sides. In particular x<=C(min(u,v)+y).

If y>x/2 expansion is automatic. If u or v vanishes then y>=x/C. Otherwise the proper-set tests on S∪∂S and W−S give

    2y > g(u)+g(v)-g(m) >= min(u,v)/(s L^2),
    L=ceil(log_2(2m)).

The charge inequality is c(S∪∂S)+c(W−S)<=c(W)+2y: only the y common sites can add new charges. The lower bound uses the difference of the denominators for min(u,v)<=m/2, keeping the larger term at denominator log_2(2m). This proves expansion at least 1/[C(2sL^2+1)]. No degree assumption has entered.

## 3. Explicit scale ledger

The following threshold is absurdly large, but fully specified from the indicated earlier finite order function U and the integer s. Let

    D_s=20(s^2+4)J^2,
    C_0=1+s^2 ceil(log_2 D_s).

Require also 4θ C_0<=1/4000, an explicitly decidable integer condition which holds for all sufficiently large s (and can simply be included in the selection of s). Define

    T=max(2^100, 100sC, 10^8 s^2 C_0, 10^4 D_s, K+3),
    M_s=2^(2^T).

We claim every minimal W in Section 2 has m<M_s. Assume the contrary, so L>=2^T. Use the stable routing parameter

    R=100sC L^2,        ℓ=log_2 R,        q_0=R^325,
    h=ceil(sqrt L).

All are defined on actual integer counts; powers of R are exact, and inequalities with logs can be checked using rational upper bounds. Since T<=log_2 L and 100sC<=T, we have R<=L^3, ℓ<=3log_2 L. Also log_2(2|W|)<=R, |W|>=m>2^(L−2)>R^1000, and R>=2^71. Section 2 gives physical expansion >=R^(-2). We use Mabel's [explicit stable-modulus ledger](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/explicit_core_cutoff.md#making-sufficiently-large-in-the-stable-inputs-explicit), [stable expansion](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/stable_expander.md) and [the physical skeleton construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/trunc_skeleton.md). They are named written inputs, not newly independently kernel-verified.

Deleting Q of at most q_0 physical sites yields a physical graph E with a central 3-connected skeleton S, a>R^490 anchors, expansion of S at least 1/(4R^2), and private off-anchor pieces of physical order <=20R^2, each seeing at most two anchors. The modulus H has an odd factor; otherwise the stable cycle interval contains a dyadic divisible by H. No power-price path (including price one or two) joins different S anchors in E. In particular every link of S uses a nonempty piece. All S anchors are original: an anchor inside a nonoriginal component of W would be separated by at most two original poles from the many other anchors (a>K+2), contrary to the physical three-fan supplied by S. Thus original counts may be used for all these anchors even at unbounded original degree.

## 4. Actual repeated-label accounting at arbitrary degree

For a piece P write p for its number of original anchors (not its physical order), d_P for its charge count from (4), Q_P for its distinct neighbors in Q, x_P=d_P−θ p.

Set aside Q, pieces with a site seeing two Q labels, pieces adjacent to any nonoriginal Q site, and pieces containing an original site with at least three original logical neighbors among the original Q sites. The first exception uses at most one site per unordered Q pair by square exclusion. Each nonoriginal Q site has physical degree at most K+2 (belongs to just one original slot). There are at most 2q_0 sites in the last exception, since keeping just the edges from t such sites to the original Q sites gives 3t<=2(t+q_0) by 2-degeneracy of the genuine original logical graph, without its virtual marker. Thus the **physical** exceptional volume is at most

    E_0=q_0+20R^2[binom(q_0,2)+(K+2)q_0+2q_0] < R^655.

For a remaining P with p>0, |Q_P|<=2p. All its Q neighbors are original after the exceptions. If the last edge to a Q neighbor is through a nonoriginal fragment, that fragment has no contact with a nonoriginal Q site and must belong to a real original slot with its other anchor in P, since P is connected and contains an original. If no such anchor lies in P the fragment cannot connect to another slot without going through an anchor outside P. Hence each Q label is a logical neighbor of one of the p original sites in P, with at most two each. For p=0 the bound is at most two Q labels, the poles of its single original slot. We pay no number of incidences at a Q label, however high its degree.

For a family I of remaining pieces include the interiors, every adjacent S anchor, and every actual adjacent Q label in W to form V. For t=sum p over I we have

    t<=m(V)<=t+2|I|+|union Q_P|,
    c(V)<=sum(d_P+2)+|union Q_P|.                    (5)

All uncharged interior sites retain exactly the X stars they had in W. Included outside labels are charged unconditionally, not presumed to regain their original stars.

**Medium originals.** For s^2<p<h set aside pieces with x_P+4<=p/[s log_2(6p^2)]. There cannot be p such pieces at one p with the same Q_P. Their t=p^2, the common Q labels cost at most 2p, and (5) would give c(V)<=g(p^2)<=g(m(V)), with m(V)<=p^2+4p<m. The vertex set is a proper subset of W containing originals, impossible. Counting label sets of size at most 2p, the exceptional physical volume is bounded by

    E_1=20R^2 h^2 (1+q_0)^(2h).

**Large originals.** For p>=h set aside pieces with x_P+2<=p/(1000sℓ). There cannot be R^400 such pieces. Choose that many. Their t is between R^400 and 20R^402<R^404. The grand union of Q labels costs at most q_0<=t/(1000sℓ). Thus c(V)<=θ t+t/(500sℓ)<g(t) since log_2(2t)<=405ℓ, while m(V)<R^405<m. This is the same forbidden proper-subset test, now without matching label patterns. Their exceptional volume is at most E_2=20R^402.

Let e=E_0+E_1+E_2. In the scale ledger e<2^(L/2). Explicitly h<=2sqrt L, log_2(1+q_0)<=976 log_2 L, so log_2 E_1<4000sqrt L log_2 L < L/4. The other two logs are at most 655ℓ and 403ℓ, also <L/4. These bounds hold for L>=2^T by monotonicity of sqrt L/log L and L/log L above 2^100. In particular no maximum degree is hidden in e.

A surviving piece is good if p<=s^2 and d_P=0. Every other surviving piece is bad and satisfies

    x_P >= 1/2 + p/(2000s^2 ℓ).                      (6)

For p<=s^2 use d_P>=1 and θ p<=s^(-3). For s^2<p<h the excluded threshold y=p/[s log_2(6p^2)] is at least s/log_2(6s^4)>9 (increasing on the range) and log_2(6p^2)<=2ℓ, so x_P>y−4>=1/2+y/2. For p>=h use h/(1000sℓ)>=4 (L>=2^T, s<=log L, ℓ<=3log L). Then x_P>p/(1000sℓ)−2 >=1/2+p/(2000s^2ℓ).

## 5. The bounded-price physical contradiction

Write U_0=a+sum_(good) p+e and j for the number of bad pieces. Charge the actual original sites in exceptional pieces by their upper physical volume e. Summing (6) and using (4) gives

    m <= U_0 + 2000s^2 ℓ [m/(s log_2(2m))+θ U_0],
    j <= 2[m/(s log_2(2m))+θ U_0].

With 4000sℓ/L<1/2 this implies U_0>=m/(5000s^2ℓ).

Every simple path through a good piece, including a route to a label or two roots, has price <=D_s. There are at most s^2 original internal sites, plus two roots and endpoints, with intervening segments inside original slots each of length <=8J^2. This also applies to the actual return from a failed fold below: the Q endpoints are original, as pieces adjacent to nonoriginal Q sites were excluded.

Every good piece supplies a power-price path between distinct exterior sites in S∪Q. If some internal site sees two exterior sites use price two. Otherwise identify just the exterior contacts with one fresh vertex, retaining the full stars in the piece. With zero or one exterior edge the piece alone (pruning the optional added leaf) contradicts the one-defect comparison. With at least two, the folded graph is simple and the only possible bivalent is the new apex. The comparison forces a dyadic using it. Opening at its two incidences gives different actual labels, since equal labels would already yield a physical dyadic. The folded comparison has at most 20R^2+1<m<=the actual physical order<N. Both ends cannot be S anchors, by the odd stable modulus. Interiors of these selected paths are disjoint across pieces.

At a fixed power price the projected pairs are simple and square-free: a repeated pair would give twice that power, and a square would give four times it, both dyadics. For pairs from S anchors to Q labels, sum d_a<=1+binom(d_a,2) over anchors; each unordered pair of labels occurs in at most one such anchor's neighborhood. Along with pairs internal to Q this gives at most a+2q_0^2 pairs per power price. Therefore

    U_0 <= C_0(a+2q_0^2)+e <= 2C_0 a,
    a >= m/(10000s^2 ℓ C_0),
    j/a <= 40000sℓ C_0/L+4θ C_0 < 1/2000,
    e/a < 1/2000.                                  (7)

For the second inequality 2C_0 q_0^2+e<=U_0/2; use U_0's lower bound, R<=L^3, C_0<=T<=log L, e<2^(L/2). The strict ratios follow from the selection of s and L>=2^T. In particular 2(e+j) is smaller than 1/4 of a. These are actual bounds at the specified finite cutoff, not asymptotic normalized statements.

Each nongood S link uses a distinct bad or exceptional piece. A maximal matching of good links has at least a/(24R^2) edges: either matched endpoints cover a quarter of a, or at least half the anchors avoid both matching endpoints and non-good incidences. Choose floor(a/2) of those anchors, whose neighbors all are matched by maximality. Use the expansion >=1/(4R^2). In the scale ledger the lower bound in (7) gives a/(24R^2)>R^900 (take logs; (902ℓ+log_2(240000s^2ℓ C_0))<L−2). Each good through price is <=D_s, so H<=2D_s.

For every matched good slot retain its two poles and interior with the attached pieces, not attachments at its poles. Fold Q labels touching its interior to a single apex z, using just those contacts. This fold is simple by the excluded two-neighbor exception. A dyadic in the fold uses z and opens to a power path between two distinct actual Q labels, including possibly the two poles. Its cost is <=D_s by the internal segment estimate. Distinct matched slots have disjoint supports even at their poles. Thus failed folds account for at most q_0^2 ceil(log_2 D_s)<R^651 slots. The label and price of each such return are real.

For each surviving fold apply Mabel's [bounded spoke theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/bounded_spoke.md) with its actual full internal stars and the stable congruence, using comparisons of order at most 20R^2+3<m<N. This theorem supplies a real pole passage P and an internal position i from which a power-price spoke a' leads to a genuine Q label, otherwise off P, with 2a' divisible by the two-part of H. If there is no Q label such a surviving slot is already impossible. Both prices |P| and a' are bounded by D_s, as is i. Each anchor potential takes at most two values. Thus the number of records consisting of the Q label, two pole potentials, |P|,i,a' is at most 4q_0 D_s^3<R^329. There are more than R^10 matched copies of one record.

Use [the two-compatible-links lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/trunc_skeleton.md#choosing-two-links) and [the actual shared-label return](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/outside_residues.md#two-slots-and-an-actual-shared-label). They use the prefix and suffix of distinct matched slots and the shared real label once. Their outside path has price b=|P|+2a'<=3D_s. Forbid both slot interiors; with the two chosen logical links removed and one further deletion the surviving anchor skeleton stays connected. Its enormous surviving anchor count ensures it lies in the majority component by the physical expansion: a component of at most half E has order at most 2R^2(40R^2+1) after these exclusions. Thus the endpoint test from stable routing holds.

Write H=2^v h_o with h_o odd. The powers 2a' times successive powers of 2 of exponent a multiple of the order of 2 modulo h_o preserve its residue modulo H, since 2a' is divisible by 2^v. The period is at most H<=2D_s. The first such power P_* >=R^40+b is at most 2^(2D_s)(R^40+3D_s). This is <m/R^14: taking log_2, 2D_s+55ℓ+10<L−2, by the threshold T. The prescribed return of price P_*−b therefore exists and closes a simple physical dyadic. This contradicts avoidance and proves m<M_s.

For clarity, the loose scale comparisons in (7) and this closing step need no implicit unknown constants: all s,C,C_0,D_s,K are at most T, ℓ<=3log_2 L, log_2 L>=T>=2^100. Powers of L and log L are dominated by 2^(L/4) in the stated inequalities, and polynomial ratios in log L divided by L or sqrt L decrease beyond this range. For example e<2^(L/2), 2C_0q_0^2+e<2^(3L/4)<2^(L−2)/(10000s^2ℓ). Also 40000sℓ C_0/L <=120000(log_2 L)^3/L<1/4000. The displayed cutoff uses these very conservative inequalities rather than an attempted small numerical estimate.

## 6. Recovered logical region and finite test, with no degree bound

The bounded W just proved has 1<=c(W)<=2m/s, since if c(W)=0 its full stars make a smaller minimum-degree-three witness. Thus m>=s/2. Keep all m original anchors of W and exactly the complete real slots contained in W. Mark each charged original site and the retained anchors of any slot containing a charged nonoriginal site. If an incomplete slot has no charged nonoriginal site in W, every retained component of its interior has all X incidences. Each entire open component of a full slot touches both original poles, by its connected pole-completion property. Consequently a missing part either has a charged nonoriginal site or causes its retained pole to lose a first incidence; this also covers an entirely omitted interior with a direct unit edge still present. Therefore any retained unmarked anchor keeps its whole original logical star, including all its original real slot incidences. There are at most 3c(W)<=6m/s marked anchors.

The recovered region has:

* logical order r=m<M_s, mark set Z' with |Z'|<=6r/s; maximum logical degree unrestricted except by r−1;
* all real slots maximum price <=J=s^8; physical order <=(1+2K)r;
* full physical stars at nonanchors and unmarked anchors, the three-neighbor property on logical subsets off Z' (with at least three other logical sites), and every inherited actual slot condition and circuit inequality;
* physical order strictly below N, so no one-defect witness anywhere through its order.

Unlike Pass 328, this extractor uses neither a fixed degree bound nor the effective embedded-loss constant A. It obtains one bounded almost complete region, not a partition; no claim is made that most of the original vertices are in disjoint such regions at unrestricted degree. It is an effectivization of the already written weighted patch extraction, stopping before the separate adjustable-block counting that uses embedded loss.

**Finite certificate correctness.** Fix actual circuit/slot parameters (for example J_slot,δ_slot, or signed η,K0), including their real menu and join tests. Select s as above, growing s, and compute J,K,M_s. Enumerate all abstract partial skeletons of order r<M_s with marks <=6r/s and the above real slot and physical-size tests. Test the logical three-neighbor property, the full degree conditions, physical dyadic avoidance, the fixed-data/circuit inequalities, and the absence of any one-defect witness up to the full physical order by finite enumeration. No unknown outer graph or N is used in acceptance. If a round is empty, any actual torso with d<=θ n/20 at those data is impossible. For the full rigid body d<=3 (parent omission and padding) this would give the explicit ceiling n<60s^5. One can equivalently use the verified cutoff M_s as a loose upper bound. This conclusion follows from the finite extraction directly, without a limiting assumption. If a one-defect graph is actually found during the comparison search, independently verify it and apply the two-copy wedge; do not confuse rejection of a partial candidate with finding such a graph.

**Outer termination not established.** A nonempty candidate at every s would give abstract growing regions with few logical damaged sites, but the degree bound and the retained through-price cap now grow with s. Mabel's [fixed-slot ceiling](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/fixed_slot_ceiling.md) is stated for full rigid atoms with an opening marker, not arbitrary partial near-closed graphs with many marked sites. Completing these marks to a virtual clique is valid for connectivity only; it does not give a physical dyadic-free full body or a price for the added edges. Even if the marked fraction tends to zero relative to logical order, it need not be sparse relative to the longest physical path used in the growing proof. The bounded-degree localized loss theorem used in Pass 328 does not extend merely by taking its degree bound after each s. To establish termination here one needs exactly that localized arbitrary-degree loss theorem, or a new finite completion/obstruction certificate. This is the next target, not a silently asserted consequence of Mabel's full-atom result.

### A second finite test that would close the feedback, without the unknown route threshold

There is a direct compositional certificate target using two searches, rather than choosing an allowance A_route after seeing its bound. Fix interval parameters J_slot,δ_slot with 0<δ_slot<γ, where γ is the licensed uniform charged-margin constant in [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/general_pole_geometry.md). Run the degree-free regional search above with these data. Suppose an empty round is verified, giving the full-rigid cutoff B=max(4,60s^5). Use Mabel's [general pole bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/general_pole_bound.md) to obtain the finite catalogue of two-port bodies of order below N having only skeletons of order <=B; its terminating height search returns a bound J_B and the accepted bodies. Here and below these procedures are under their named prior proof inputs. The catalogue includes all smaller bodies if a first large rigid node is chosen in an actual decomposition.

A real slot in that first large node consists of any number k of catalogue children, with charged sets X_i=1+L_i, maxima m_i<=J_B and actual translation 1−z. Test that **every such slot with p>J_slot** has an integer interval with excess >=δ_slot p. This is itself a finite test despite the unbounded length k of a series. For k>=J_B+1 use the bounded sumset lemma of general_pole_bound: the interval at the extreme sum loses at most J_B(J_B+1) at each end. The charged margin and actual translation give interval excess at least

    γ sum m_i − 3 J_B(J_B+1) − 1

and p=1−z+sum m_i<=1+sum m_i. Thus it suffices that sum m_i >= [3 J_B(J_B+1)+1+δ_slot]/(γ−δ_slot). In particular all k>=k0 satisfy the required interval condition, with

    k0=max(J_B+1, ceil([3 J_B(J_B+1)+2]/(γ−δ_slot))).

For 1<=k<k0 enumerate all sums from the finite catalogue and z in [0,k+1], keeping actual allowed joins if checked (testing all these z is a stronger sufficient test). The bare edge case p=1 is below J_slot>=1. The interval criterion is integer arithmetic on the exact menus, not a route density approximation.

If both finite tests pass at the *same* J_slot,δ_slot, no lowest rigid skeleton of order >B can occur: all its proper children have the bounded catalogue, hence its slots satisfy the required fixed data, contradicting the empty-round cutoff. It follows that **all** rigid skeletons of the actual one-defect minimum have order <=B. The general body bound and the serial quadratic cutoff of [Pass 325](Pass-325.md) then give N<=1+J_B(J_B−3)^2 in the genuine defect branch (with J_B enlarged to at least six). The standard no-defect 3-connected cubic branch has N<=3A_* under the effective embedded-loss result. The unrestricted minimum m<=2N−1 follows by the wedge comparison. If N is infinite the conjecture follows directly instead.

This supplies a fully specified additional sufficient finite test, not a proof that it succeeds. It avoids relying on a numerical value of the asymptotic route allowance threshold, but the dependence B on J_slot,δ_slot requires both tests to pass simultaneously; the selection of a favorable pair and evaluation of either certificate remain open. If the catalogue slot test fails one must not simply enlarge J_slot without redoing the regional search. This is precisely the fixed-parameter feedback warned about in [finite scope](https://github.com/EvanDashRust/Conjecture-Killers/blob/be10d47fe700c45975281d98f3c0a84c3f5bcb9d/Research/Erdos64/work/astra63/finite_scope.md), now phrased as two concrete finite predicates. There is no unrestricted upper ceiling yet.

## 7. Controls and scope

[Pass329Control.js](Pass329Control.js), [receipt](Pass329Control.json) check 3,000 arithmetic parameter sets and each of the three piece-excess regimes, 3,000 shared-label charge cases and record bounds, plus 3,928 actual finite star-split inequalities and 3,928 square-free two-label projections. The arithmetic controls use finite moderate illustrative scales, not numerical enumeration up to M_s; the inequalities at the indicated symbolic cutoff are proved above. The stable-expansion and bounded-spoke theorems are existing written structural inputs, not replayed or Lean certified in this pass.

Start main 59d5a42, Mabel be10d47, Clarence 83e9975, Eastern 55ced8d. This is a finite degree-free reduction at fixed cost; the strongest full-atom growing theorem and its quantifier limitation remain as stated in Pass 328.
