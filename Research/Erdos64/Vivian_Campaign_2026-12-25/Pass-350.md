# Pass 350 — Virtual three-contact stars from true pair menus

28 December 2026 UTC. **Written finite generalization with independent controls.** The remaining central three-contact block need not have physically disjoint arms to be excluded. We can use a virtual star whenever its three proper pair menus offer weak intervals whose lower prices satisfy the strict triangle inequalities. The construction handles half-integral arm coordinates and mere additive excess one on each **pair**, rather than requiring excess one on every arm. No actual paths from different turns of the same central region are combined. At a minimal low cutoff for a gap at least 1920 times the original low threshold, an exterior consisting entirely of qualifying two-contact and these three-contact regions is impossible. The unrestricted ceiling remains open.

## 1. Framework and the new pair-interface hypothesis

Start with an ordinary full 2-connected body X of order strictly below N and a true terminal gap (L_0,H_0), G=H_0−L_0>=1920L_0. As in [Pass 349](Pass-349.md), choose among actual ordinary full sub-bodies with this gap size one of minimum positive low cutoff L<=L_0, then least order. Its real low-path core S, the union of all terminal paths of length <=L, is induced, has diameter at most L and circumference at most 2L by [Pass 348](Pass-348.md). Every remote component Y of X−S has mutually separated core contacts T_Y, at distance at least G within Y with its contacts and no core edges. In particular the minimum of each **proper** pair menu (all open interior in Y, no other contact) is at least G.

For the present exclusion assume each Y is either a two-contact ordinary piece supplying a weak interval [l,u] with u>=2l+1, or has exactly three distinct contacts and satisfies this new numerical condition:

    [L_ij, 2L_ij+1] is contained in the true proper pair menu,
    and L_ij+L_ik > L_jk for every permutation of i,j,k.     (1)

All L_ij here are positive integers, and each is >=G. The upper endpoint requirement means every integer in the displayed interval occurs. The actual paths realizing different pair menus can overlap arbitrarily. In particular no private arms, central vertex or fixed degrees of the contacts inside Y are assumed.

Introduce one **virtual** hub for each such triple, with one virtual arm to each actual contact, setting its arithmetic lower coordinate

    l_i=(L_ij+L_ik−L_jk)/2 >0.                              (2)

Then l_i+l_j=L_ij exactly, and the three l_i are either all integers or all half-integers with fractional part one half. A simple circuit in the graph of virtual hubs visits any hub at most once, using two distinct arms; that pair is realized by one proper passage in its own actual Y. Hence any such circuit, with several different virtual regions used if needed, can use independent pair prices. It need not and must not choose a path for each individual virtual arm. This removes the private-star geometry requirement of Pass 349 in the three-contact case.

## 2. Lower-price scale dichotomy still holds

For each triple, use a shortest real unit path in S between the two contacts, of length y_ij<=L. The actual cycle with a proper pair passage offers [L_ij+y_ij,2L_ij+1+y_ij]. At its lower power D_ij,

    D_ij=L_ij+r_ij, 1<=r_ij<=L−1,

by the two strict band tests, as in Pass 349. All D_ij>=G+1. Set a=min_i l_i, and call its index i. If 4a>G call all three arms large. Otherwise

    D_jk-(D_ij+D_ik)=-2a+r_jk-r_ij-r_ik

has absolute value <G (G>=1920L). Distinct powers have sum at distance at least the smaller from any power, so D_ij=D_ik=P. The only power within distance <G of 2P is 2P. Thus D_jk=2P and 2a=r_jk-r_ij-r_ik<=L−3. The unique small arm has l_i< L/2 (possibly as small as one half), and the others have l_j>=G−l_i. As before the small arm cannot be of an intermediate size. Select every arm of an all-large triple and both large arms of a cheap-arm triple; keep its small arm as one light pendant bridge. Select each ordinary two-contact piece.

The chosen **virtual** upper coordinates on selected arms will be u_i=2l_i when the l_i are integers, and u_i=2l_i+1/2 when they are half-integers. For the cheap pendant bridge use lower d=l_i and upper

    b=2l_i+1      (integer coordinate),
    b=2l_i+1/2    (half-integer coordinate).                (3)

Notice b>=2d, b>d and b<L. There is no assertion that these individual coordinates are through prices of any one piece. For a pair with the cheap arm at d and the other at its chosen upper, the sum is an integer <=2L_ij+1. When the cheap arm is raised to b, the sum with the selected upper is exactly 2L_ij+1. For two large arms their chosen endpoint sums are integral, and upper sum <=2L_ij+1. All intervening integral pair sums are permitted by (1).

## 3. Topology and gap descent for a virtual representation

Form G_0 on the actual core sites and on the virtual hubs, retaining S unit, the ordinary two-contact links and the three arms to each hub. As in Pass 349, two weak two-contact slots cannot have the same pair or be parallel to a unit adjacency by the independent cycle sum. Thus G_0 is simple. It is 2-connected: removing a core site, project actual X paths between surviving core sites through the remote components to walks in G_0 (then erase repetitions). Each hub still sees at least two surviving contacts. Removing a virtual hub leaves S connected, with all other hubs linked to it. Every core nonterminal has at least two unit incidences from its low witness and either a full original star or at least one added distinct link/arm, and each hub has degree three; only s,t can be bivalent. If there are just two core sites, a triple is impossible and the two-contact case is already excluded by Pass 348.

The two-mark cut condition holds by exactly the same **minimal-low-cutoff argument** as Pass 349, with no need for physical hubs. For a cut of size <=2 separating link ends, zero core edges crossing is impossible (S sits on one shore, hubs on the other have degree three). One core edge must be a bridge of S and each bridge separates s,t by the low-witness definition. If two core edges cross and both marks lie outside a shore containing link ends, all virtual arms of every involved region have their hub and contacts on the same side. Expand that entire actual Y there, placing no virtual vertex in the physical comparison. The real shore has exactly two real bare boundary edges. Its distinct inner attachments x,y have a low through choice, obtained from a low s-t witness visiting a shore core site. That witness fixes real outside flanks costing c>=2. The shore also has a true x-y path visiting a remote interior vertex (its completion by xy is 2-connected and the two-fan test gives such a passage), whose extension along the same flanks cannot be low. Thus its menu has translated gap (L−c,H−c) of size G. The actual block chain between the attachments consists of true ordinary full blocks and bridges, by the one-defect comparison. Pass 347's independent-series transfer finds a full sub-body with low cutoff <L. This contradicts minimality. Therefore every such small cut splits the marks. The reasoning only expands a region as a whole at a two-core-edge cut, never an individual virtual arm.

## 4. Scaled band assignment despite pair-only availability

Scale all numerical prices by two: actual core edges have numerical d=b=2, the ordinary selected two-contact prices are doubled, and the virtual arm endpoints from Section 2 are doubled to integers. On the light graph use the doubled d cost of the cheap stub. The selected widths W in these units are >G/2 (direct slots have minimum >=G), hence W>=960L. All selected excesses are NONNEGATIVE (integer-coordinate virtual arms have scaled excess zero), not necessarily at least one.

For every simple circuit in G_0 with light prices fixed at d, the unscaled lower and chosen upper total are integers: at each virtual hub either two selected arms occur, or its cheap fixed arm and one selected arm occur. Section 2 shows the whole integer interval between these pair endpoint totals lies in its proper pair menu. Direct slots have their genuine independent intervals. Consequently the independent total interval at d, when doubled, contains no dyadic: every dyadic in it would be even and halve to an actual allowed integer cycle length which is dyadic (a doubled physical cycle has length at least six). This licenses full integer-interval arithmetic in the doubled units. Artificial individual arm prices need not be realizable; only these simple-circuit intervals are tested.

The band additivity proofs of [band prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/ade176902ed90ba885b75b7b638e260d28fdebb2/Research/Erdos64/work/astra63/band_prices.md) and [Pass 343](Pass-343.md) work unchanged when each excess is nonnegative. Specifically their per-cycle tests (with scaled integer endpoints) give 0<D−l(A)<y and D>=w(A)+2 using a(A)>=0; in a simple quotient circuit the individual nonnegative excess is bounded by the total. These are the only sign uses for the rounding, the positive class prices, and the repeated-visit argument. No lower bound one per edge enters their algebraic proof.

We use the same tailored forests as in Pass 349. The subgraph at d is subdivided to unit edges solely for the price test. Its light quotient Q has circumference at most two (one core component with cheap stubs; isolated hubs of large triples; loops and parallel pairs). Shortest scaled d-distance between light incidences is at most 4L, and the minimum-parity-join tailored forest has turns at most 24L by [Mabel's lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/ade176902ed90ba885b75b7b638e260d28fdebb2/Research/Erdos64/work/astra63/metric_exterior.md#a-forest-tailored-to-a-parity-join). Pass 343 applies with 40(24L)=960L<=W. Different such forests give the same assigned lower powers on simple quotient circuits because their total turn costs are <=48L and the powers are multiples of the least dyadic >=W+2. Decomposition of an even projected set into simple quotient circuits transfers the assignment to every minimum join forest. As in Pass 349, write r_e=p_e−l_e using **scaled** selected lower coordinates. The result is

    r(C∩F)<d(C−F)                                         (4)

on every simple circuit using F, including repeated visits to the core component. No physical degree or order comparison uses the subdivision.

For the upper tests consider only simple quotient circuits, which meet the core at most once. Their core path can be changed by induced flips of magnitude at most 4L−4 in doubled cost, well below W+2. Thus the occupied band does not switch from shortest to longest core path in S. On a direct-slot loop use its doubled chosen upper endpoint. On a loop from a cheap triple take the actual pair upper endpoint 2L_ij+1 unscaled; by (3) this is exactly cheap b plus selected u_i. On a two-arm circuit through an isolated virtual hub use 2L_ij+1 as actual pair upper, even when this exceeds the two chosen artificial integer-coordinate uppers by one. All these upper extensions are in the same true interval at the fixed core path and therefore in the same band. Let B(D) denote the longest light turn cost at doubled b-costs, and retain r(D) as the scaled offset sum. Every **actual** upper test is even in the scaled units, so its strict gap below twice the lower power is at least two. Hence

    2r(D)>=B(D)+4     if D is a direct-slot loop;
    2r(D)>=B(D)+2     if D is a cheap-triple loop;
    2r(D)>=B(D)+4     if D is an all-large triple pair.    (5)

For the cheap loop the scaled selected excess is zero or one, retained nonnegative. The lower shift includes the cheap d-cost, while B(D) includes its doubled b-cost. For the pair, the scaled actual pair excess is two regardless of fractional parts. This is why we can work with additive excess one on a pair without claiming it on both virtual arms.

## 5. Double-credit accounting and exceptional arms

Use the two-mark cut-dual calculation of Pass 349, now in doubled numerical units. Let m=|F|, m_dir be the direct-link count, R=sum r_e and Lambda the retained cut mass (exactly one link per retained cut), so R<=Lambda by (4). Give simple quotient circuits the twice-normalized even-set weights x_D so every link has load one, and B=sum_D x_D B(D). The three types in (5) give

    2R >= B+2m+2m_dir.                                    (6)

Indeed each loop contributes at least two, direct loops contribute four, and each two-link circuit contributes four. This is exact even when virtual arm excesses are individually zero.

The light graph is S with at most one pendant bridge per cheap triple and isolated hubs. Every nonbridge light block is a genuine subgraph of S with comparison order below N. Its turn costs are now twice the true lengths. The component-offset proof gives B_K>=2 Lambda_K for three or more exits, and for two exits the actual site-deficit estimate doubled gives

    B_K>=2 Lambda_K+2−2 floor(3g_K/2),

with g_K the markers off the exits. An unmarked such block pays TWO units, and a single block holding both marks could cost four. These are physical comparisons, not comparisons on virtual subdivisions.

For bridges the retained cut capacities yield

    2 Lambda <= 2 sum_K Lambda_K + sum_f d_f + sum_exceptional d_f,

where here d_f,b_f refer to doubled light bridge costs. An exceptional bridge is one forming a cut of size two with a link. No cheap pendant stub can be exceptional: deleting it and any one link still leaves its triple hub connected to S via the other selected arm, and all other hubs retain a connection as well, with S intact. Thus every exceptional bridge is a core bridge of cost two. Cheap bridges instead give a strictly positive charge surplus

    E=sum_(cheap stubs)(b_f−d_f)>0 if any exists.

As in Pass 349, using the two-mark cut condition, each exceptional bridge has a unique partner link, and every successive pair of exceptional bridges partnered to the same link gives a distinct unmarked two-exit credit block. Their intervening shore has neither mark nor link end, and cannot contain a virtual hub or weighted stub, so those credit blocks are real bare blocks. If there are m_exc distinct links with exceptional partners and b_* exceptional bridges, at least b_*−m_exc such blocks are available. The disjointness proof from component_offsets is unchanged (a common block traversal for two different partner links would imply their pair cut, contradicting uniqueness by cut symmetric difference). All nonbridge block and bridge load arguments apply with doubled prices. Consequently, when no block has both marks off its exits,

    2 Lambda <= B + 2m_exc − E.                            (7)

If that marked deficit block exists, no exceptional bridge can separate the two contained marks without crossing that block, and instead

    2 Lambda <= B + 4 − E.                                (8)

Here is an extra topological saving specific to these virtual triples. The bridges of S all separate s,t, hence in its bridge tree they form a single ordered chain. A cut with one such bridge and one arm of an all-large triple must split off its contact from BOTH other contacts in the chain order; all the other arms stay on the hub's shore. At most two of the three contacts can ever be isolated this way: the unique extreme one on each end of the chain. In particular at least one selected arm of every all-large triple has no exceptional partner. This count does not require a degree bound, distinct bridge levels for the contacts, a path-length assumption between them, or a physical hub.

Now (6) contradicts (7): if some direct-slot loop is present then m_dir>0; if an all-large triple is present then m_exc<=m−1; and otherwise all selected links are from cheap triples so E>0. In all cases 2 Lambda<2R. For (8) the same contradiction is immediate when m>=3. With m=2, either there is a direct link adding positive slack in (6) or there is one cheap triple giving E>0. The m=1 direct-only case was already handled by Pass 348. This proves the claimed exclusion. The twofold scaling and exceptional-partner saving are needed because the pair's additive excess one need not divide into unit excesses on both arms.

## 6. Interpretation for the real central three-contact case

**Finite reduction.** Under a gap >=1920 times its low cutoff, the minimal-low-cutoff actual body cannot consist only of two-contact weak-interval pieces and three-contact regions satisfying (1). Thus if all its remote components have at most three distinct contacts and the two-contact pieces have weak intervals, some central three-contact component must lack a weak interval for a proper pair OR every joint choice of the three weak intervals has at least one nonpositive triangle coordinate. Or a component with at least four contacts remains. All of this concerns actual proper pair menus; no order bound on the central region, degree bound or slope assumption is needed.

In particular if a genuine central three-contact region supplies one weak interval per proper pair all in the same lower dyadic scale D when closed with shortest core paths, the triangle inequalities in (1) hold automatically: L_ij lies strictly between D−L and D and D>=G+1>>L. It is excluded as part of an otherwise qualifying exterior. The outstanding triangle-inequality failure is therefore a real price-scale disparity, not arbitrary path overlap.

Applied to Pass 346's hidden second slot via Pass 347, L_0<=2K−4 and G=W+2, so W+2>=1920(2K−4) forces such an alternative in a minimal translated-gap descendant (or failure of the required slot intervals). This advances the central-block case of Pass 349 while retaining its strict actual comparisons. It does not establish the required pair intervals or triangular compatibility in the remaining central blocks, nor handle arbitrary multi-contact regions. The upper vise is still open.

## 7. Independent controls and Mabel's parallel progress

[Control](Pass350Control.js), [receipt](Pass350Control.json). Reconstruct 2,931,803 triples of pair endpoints from powers and small offsets. Of the 458,081 positive-coordinate triples, 235,987 have large pair sums; 118,872 half-integral and 117,115 integral cases, 7,530 cheap cases and 707,961 exact scaled pair endpoint/parity checks all passed. Independently test 10,000 synthetic arrangements of distinct contact positions on core bridge chains, with 20,000 isolated extreme-contact incidences and 47,582 cheap-stub partner exclusions. These controls verify the arithmetic and chain logic, not existence of a dyadic-free full body or a Lean kernel proof. No external scripts executed.

Mabel's latest [ade1769](https://github.com/EvanDashRust/Conjecture-Killers/commit/ade176902ed90ba885b75b7b638e260d28fdebb2) removes the descendant degree-integrability hypothesis from the actual rim-price tightness count using a new finite terminal-few-lengths argument. The bounded-degree current atom still underlies fragmentation/flags and limiting-line access. Her price-fragmentation lemma charges a fixed constant per damaged site and a selectable small fraction of all sites, giving at most two ends in the flagged limiting geometry. This is a meaningful separate attack on the growing-atom regime but still needs the one-ended/two-ended assembly and an unrestricted-current-degree transfer. Eastern Front and Clarence unchanged at [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4) and [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) at start.

**Unrestricted ceiling open.**
