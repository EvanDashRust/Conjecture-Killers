# Pass 491 — Cheap-slot radius transfer and a genuine new-label matching

29 December 2026 UTC. Continue [Pass 490](Pass-490.md), pivoting from the pure ticket arithmetic to the complete physical rigid geometry. Mabel's pinned head is still [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63). The new result is a **finite bounded-price closure of the congruent rigid skeleton at arbitrary degree**, together with a quantitative alternative at unbounded prices: a large region must have many distinct dirty-link endpoints. A second result uses the same physical radius theorem to force actual bounded-price connections from cheap leaves/anchors to distinct new labels. The radius constants come from earlier written results and are not numerically evaluated in this pass.

## 1. The inherited physical radius law and its exact license

Use the genuine one-defect minimum N, possibly infinite. Mabel's written [radius_N theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/radius_N.md) states: for fixed physical radius r there are finite C_r,k_r such that a simple dyadic-free graph partitioned into interior I and boundary B has

    |I| <= C_r |B|

when every interior vertex has degree at least three in the retained graph, every interior vertex has actual unit-edge distance at most r to B, and G[I] passes the one-vertex-deleted witness tests through k_r. There is no maximum degree or connectivity assumption. [Pass 330 §4](Pass-330.md) gives an effective finite-certificate approach for this radius statement, with its earlier written dependencies. We use the constants as inherited, not an already evaluated numerical radius bound.

For any graph retained literally as a subgraph of the successful U+ of order below N, with nonempty boundary, **all** the finite-order tests are automatic. If an embedding of a witness after deleting at most one vertex existed in G[I], the witness would have order at most |I|+1<=|G|<=|U+|<N. The same applies without a deletion. No further graph is constructed and no additional order extension is used in these radius applications.

Write A_r=max(1,1+C_r) and increase it if needed to be an integer. Thus total retained physical order is at most A_r times the actual boundary count. All radii below count genuine physical edges inside the retained graph; a logical graph distance or a price on a theoretical path is not substituted for a physical radius.

## 2. Real child links and a cheap restoration criterion

Fix a successful folded one-apex comparison U+ with apex v, order strictly below N, and at most d original exceptional sites outside v (including the original specified poles). Let F be its complete actual two-terminal return core. The actual SPQR expansion of a rigid node R within F is as in [Pass 483](Pass-483.md). Denote its original marker endpoints by s,t, and the number of its real skeleton sites by n_R. We discard only the marker (it is not a physical edge in any cycle or radius test).

Every actual real child link C_ab expands a simple physical return network with poles a,b, disjoint interior from other child links. A bare real edge is a link of length one. For each chosen link every interior site lies on some real a,b path (the child is 2-connected after completing the poles, or a single edge). More explicitly, a two-terminal return network has a block chain between its terminals, and each site belongs to some simple path through that chain. If every terminal path has length at most T, any interior site is within actual distance T of each pole; any two sites of that link are within distance at most 2T by joining through a pole. The latter need not be a simple concatenation, since it gives an upper bound on shortest physical distance.

Every interior site of a child has its complete F-incidences inside that child. A nonpole bivalent of F, unless it is an original exception, has to recover at least one other incidence in U+. It has either a direct edge to v or a connected side attached at its unique F joint w and seeing v. This is the same private restoration model used in Passes 477–483. For clarity an exception-free side attached only at w and not reaching v would give a forbidden one-defect comparison below N: retain that side and w, prune w if it is a leaf, and all other interior stars remain full with at most one bivalent. Thus any hanging side needed for restoring w without containing an exception sees the actual apex. The full side including its edges to w,v has no missing internal incidences. Different original joints use private side interiors off v.

At every nonexceptional bivalent we need retain **one** such restoration supplying at least one incidence. Additional direct contacts or optional sides can be omitted since degree at least three already holds. In particular:

* Call a chosen full restoration at w T-bounded if every vertex of its retained support, including w, is at distance at most T from v within that support. The direct unit is T-bounded for T>=1.
* More generally one can use the actual radius to {w,v} at most T, together with a real w-v path of length at most T, at the cost of doubling the restoration radius. For the main rigid-band theorem we use the first, direct condition.
* A genuine ordinary serial arm with maximum actual terminal path at most T and every site on such a path is T-bounded. The definition by actual radius also covers full restorations not yet expressed as such a serial chain. We do not conclude a radius bound for a general support just by knowing one chosen arm price.

For a fixed integer T>=1, classify a link as exception-dirty if its interior contains an original exception or a necessary side contains an exception and no exception-free restoration suffices. We may discard these entire links conservatively. There are at most d distinct such links: actual link interiors and their attached hanging sides are private off v, and v is not one of the original exceptions. Exceptions that lie at actual R anchors are handled as boundary sites instead. No charge for a marked anchor is duplicated over all its incident slots.

For the other links call a link **T-cheap** if its complete actual terminal maximum is at most T and at every internal bivalent one can select a full exception-free T-bounded restoration. For each cheap link fix those choices. A nonexceptional link failing this test is T-expensive. It fails either at the actual terminal-price threshold or at the required restoration radius. These are real support tests; no raw V or W interval is used.

## 3. Every internal rigid-band site of a retained cheap link is near the apex

Assume the full R terminal paths have inherited congruence modulo g>2, as in Pass 483. Use the exact band lemma in [clean_strands.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/clean_strands.md) and [UnboundedDegreeRigidPoles.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/shore_push/UnboundedDegreeRigidPoles.md):

* Each band of the real internal skeleton sites has at least two sites, connected by its actual internal links.
* The other actual links either meet an original marker pole or form one of the two-edge seams between successive bands.
* Every internal band link e has 2w(e)=0 mod g for a representative true terminal length. Therefore an internal band link cannot be bare (weight one).

A nonbare child terminal network with its inherited congruence must have an internal bivalent, independently of its price. One way to see this is the d=0 assertion of the clean-strand theorem in the special case of no internal bivalent at all: its marked-pair restrictions are vacuous and it would be a simple path of length at most three. A path without an internal bivalent is just the unit edge. Equivalently use the fixed-two-spare-step theorem on any nonbridge block in its terminal chain, since no internal degree loss is possible; otherwise the chain itself is a path. We use only this existence conclusion; no good-arm interval hypothesis is required.

Let an internal band link be T-cheap. Choose one real internal bivalent w of it and the selected bounded restoration at w. Every site of that link, including its two skeleton endpoints, is within 2T of w by the actual terminal path property. Then it is within 3T of v by the retained restoration. The endpoints in fact admit the stronger bound 2T, but it is not required.

Other cheap links may be bare. A retained terminal link has every site within T of an actual marker pole. A retained seam link has every site within T of either actual anchor. Its endpoints will be within 3T of v or themselves be boundary sites in the following cut. None of this uses a contracted virtual terminal as a real anchor.

## 4. Full rigid-band cheap closure, with a distinct dirty-endpoint ledger

Construct G_T as an **actual subgraph** of U+: retain all n_R original skeleton sites and v. Keep all T-cheap link expansions and their chosen full restorations, and omit every entire exception-dirty or T-expensive link and its private interior groups. Do not add edges; just retain the specified actual supports. At a skeleton anchor with all its incident R links kept, its physical degree is at least its ordinary skeleton degree: each link contributes a distinct physical incidence. Extra apex incidences at already-full skeleton anchors, or their optional hanging components, are not needed.

Mark the boundary S_T consisting of

    v, s, t;
    original exceptional R anchors;
    BOTH actual endpoints of every omitted link.

The order of the graph remains below N. Every unmarked site has degree at least three. Indeed a retained link's internal degree-two sites have their chosen full restorations, and the others keep all of their core incidences. The interiors of retained restoration groups are full. Every unmarked anchor other than the two marker poles has degree at least three in the simple opened R skeleton and has lost no child link.

Now take any unmarked internal R anchor. Its band interior is connected and has at least two sites, so the anchor has at least one internal band link. If such a link were omitted, the anchor would be on the boundary. Thus it has a retained internal link and is within 3T of v by §3. All interior sites of retained band links share that radius bound. All interior sites of retained seam links are within 4T of v or a marked actual anchor, and retained marker links are within T of the true marker poles. All selected restoration interiors are within T of v by definition.

Consequently G_T satisfies the physical radius law at radius 4T, with exactly the depicted actual boundary. Write B_T for the set of **distinct actual endpoints** of the omitted links, and d_a for the count of original exceptional R anchors. We obtain

    n_R+1 <= |G_T| <= A_(4T) (3+d_a+|B_T|).              (1)

This is the desired full-band closure in the bounded-price regime. There is no charge proportional to the degree of an anchor and no assumption that the real marker poles have bounded degree. In particular if every link is cheap and d_a is bounded, the actual logical size of this entire congruent R atom is bounded absolutely for fixed T, even with arbitrarily many candidate high hubs. If expensive links all terminate at a bounded set of actual anchors, the same statement holds, regardless of how many such links were considered. This is a conditional ceiling on this branch, not a bound on all possible values of T or d.

A useful counting version: if b_T is the number of nonexceptional T-expensive links, then |B_T|<=2(b_T+d), so

    b_T >= (n_R+1)/(2 A_(4T)) - (3d+3)/2.               (2)

Here we used d_a<=d and the at-most-d count of exception-dirty links. In particular, for every fixed T, a sequence of these R atoms with unbounded n_R and d=o(n_R) cannot have only a vanishing proportion of expensive links. It must have linearly many distinct dirty endpoints and linearly many nonexceptional failures of the stated cheap test (with the fixed radius constant). This is not merely an edge-count of incidences at one large-degree hub.

There is an independent actual physical mass lower bound on those expensive links. If the complete actual terminal maximum exceeds T, choose a real through path of length at least T+1, giving at least T interior sites apart from its anchors. Otherwise some nonexceptional internal bivalent admits no T-bounded full restoration. At least one valid full restoration exists, by the comparison above. Its distance from a site to v exceeds T, so a shortest actual support path to v has at least T+1 edges. Even excluding w and v, it supplies at least T vertices in that private restored-side support. Select one of these actual expensive supports per expensive link. The supports are disjoint outside their original F joints or the apex, and their counted sites miss all R anchors. Hence

    |U+| >= n_R+1 + T b_T.                             (3)

Equations (1)–(3) couple the actual cheap radius to the original dirty-price budget. The constants A_(4T) grow with T and are not evaluated; the statement by itself does not give a size-independent upper bound when T is allowed to grow. Likewise a large support radius is not automatically the true maximum of one prescribed ordinary raw menu. For a critical serial arm whose sites all lie on a terminal passage, however, an unbounded restorer radius does require unbounded true maximum, so the earlier adjacent-pole wrapper price bound can then locate it in an inner actual derivation.

## 5. Expansion of the completely cheap anchor population

There is a stronger subset version of the radius argument that does not mark all high hubs by default. Put Z equal to the subset of actual R anchors consisting of s,t, the original exceptional anchors, and the endpoints of every exception-dirty or T-expensive link. Let C be all other R anchors. Every link incident to C is cheap, and each such anchor has at least one internal band link. The apex v is not an R anchor.

Use the simple actual opened R skeleton for ordinary anchor adjacency. For any nonempty subset S of C retain all the **actual cheap links incident to S** and their chosen full restorations, together with v and their actual endpoint anchors. Mark only v and the actual outside anchor neighbors N_R(S) minus S. Do not retain unrelated links between outside anchors.

Every anchor in S is full: all its incident actual R links were kept and its physical degree is at least its ordinary R degree. Every link and restoration interior is full by the cheap definition. Each anchor in S is near v via one of its retained internal band links and an internal bivalent restore, at physical distance at most 2T. Each other retained physical site is either a boundary vertex, within T of an anchor of S via a real terminal path, or within T of v via its full restoration. Thus the retained interior is within physical radius 3T (we may safely use 4T).

The radius law, applied to this **actual** subgraph below N, now gives uniform relative vertex expansion

    |S| <= A (1+|partial_R S|),    A=A_(4T),              (4)

where partial_R S is its ordinary set of outside R anchors along actual links. In particular A is independent of the degree of those outside sites. The proof also bounds the retained physical order by A times this same boundary count. This is stronger than merely counting the whole clean region: it holds for every chosen subset, including a disconnected one.

### Distinct actual cheap connections into the dirty endpoint set

Let m be the maximum bipartite matching of actual R links from C to Z. Take a vertex cover Y_C union Y_Z of the C-Z adjacency graph of size m (or the equivalent matching deficiency form of Hall). For S=C minus Y_C, every actual R neighbor outside S lies in Y_C or Y_Z, since no uncovered C-Z link remains. When S is nonempty, (4) gives |C|-|Y_C|<=A(1+m); the bound below is trivial if S is empty. Since |Y_C|<=m,

    m >= max(0, ceil((|C|-A)/(A+1))).                    (5)

Thus a large completely cheap anchor population cannot be absorbed behind a few dirty labels through concentrated high-degree incidences. A linear fraction (at fixed T) has distinct actual cheap links to distinct real boundary anchors. These are not virtual marker contacts.

We can extend a fixed fraction of the matching links to **short open-private real access paths to the folded apex v**. For each matched c in C and z in Z, choose one cheap internal band link incident to c as a helper. It has an actual internal bivalent w and a chosen T-bounded restoration to v.

* If the helper is the matched link itself, take a real z-to-w portion of a terminal path and then an actual path in its restoration to v. The first part avoids c and has length at most T.
* Otherwise take the real z-to-c passage of the matched cheap link; use a c-to-w prefix of a true terminal path in the different helper link, avoiding its far anchor; then the actual restoration path from w to v. The total length is at most 3T.

Actual c and z sites are all distinct, with C and Z disjoint. Each route uses at most two distinct actual link interiors, and each actual link appears in at most one matched route as matched link and at most two routes as helper (its two possible C endpoints). Hence the conflict graph on these routes by shared links has maximum degree at most four. Select at least ceil(m/5) routes with disjoint actual link supports; their restorations are then also private. The only shared endpoint is v. The paths have distinct initial dirty boundary labels z, at most 3T physical edges, and avoid all other R anchors except their own possible c. No path is claimed to have a power price. The nontrivial outcome is a large bank of **short genuine paths from distinct dirty labels back to the common apex**, without any synthetic folding at those labels.

### Distance to the real dirty boundary

Take C_j to be the set of anchors in C whose ordinary logical R distance to Z is greater than j (distance infinity is allowed). Every outside neighbor of C_j in R belongs to C_(j-1) minus C_j for j>=1. Apply (4) to C_j and rearrange. With rho=A/(A+1)<1 we obtain

    |C_j| <= rho |C_(j-1)| + rho,
    |C_j| <= rho^j |C| + A.                            (6)

For each epsilon>0, at a fixed j depending only on T and epsilon, all but epsilon|C|+A of the clean anchors have an actual logical path of at most j links to a genuine dirty/exception/marker anchor. Every link on the prefix up to its first Z hit is cheap because its predecessor is in C. Its expansion can be made as a genuine physical simple path of length at most jT, by using independent real slot passages. These many short paths need not be simultaneous independent routes; (5) supplies a separate disjoint-label family and the preceding argument extracts real open-private apex access paths. This is a new exit-distance conclusion, not an assertion that all graph diameter is bounded.

## 6. A radius-based third-incidence matching for the actual high-star bank

There is a related form particularly suited to the Hall-selected critical stars of Pass 483. Use any bank of distinct actual short strands

    z_i - w_i - y_i

with distinct far endpoints y_i and actual high hubs z_i from a set H_0. Their selected critical arms at w_i are private off v. Let Y consist of a chosen subbank of far endpoints which satisfy the following **bounded support** conditions:

1. The full chosen critical arm at each w_i has all its vertices within T of {w_i,v} in its actual support.
2. At every y_i in Y one can choose real additional child links different from its selected star strand, giving at least two further physical incidences at y_i in total (a link may supply two). Each chosen link has maximum actual terminal price at most T and its internal bivalent joints have full exception-free chosen restorations within T of v, or within T of their own joint or v. Thus all interior degrees are full after retaining the selected link and its restorers.
3. The selected additional links are genuine R slots with private supports, chosen at most once as physical objects when their endpoints choose the same link. They do not overlap any selected star interiors or selected critical-arm interiors. Other target endpoints may lie in Y, in the high set H_0, or in a disjoint set of actual labels H_1. No degree bound on those labels is imposed.

All original star midpoints here are cubic with exactly the two real spokes and the ordinary-arm incidence. The degree ledger at y_i uses physical incidences, not an assumption that two edges of the skeleton always suffice if they are not retained.

Form an undirected graph Q of the chosen additional real links on Y union H_1, omitting links ending in H_0 from Q but still retaining them when needed for physical degrees. For any nonempty S subset Y, retain the actual stars of S, their private arms, and the chosen full additional links incident from S, together with their restorations. Include the real hub labels used, v, and all actual outside target sites of these links as boundary. All other physical vertices are full: the selected w sites use their two original spokes and restored arm, and each y of S has enough extra physical incidences by condition 2. Every y is within two actual unit edges of a high hub, every slot interior is within T of its retained S endpoint, and every chosen restoration within T of its joint or the apex. Thus the entire retained physical interior is within 2T+2 of the actual boundary.

With B=A_(2T+2) and h=|H_0|, the radius law gives

    |S| <= B (h+1+|partial_Q S|)                        (7)

for every S subset Y. Using the undirected Q boundary may overcount links chosen by sites outside S; this is harmless for the upper bound. Distinct actual target labels are counted only once, regardless of the number of their incidences. Condition (7) therefore extends the older bare-common-neighbor restrictions to arbitrary bounded-price full slot supports. No assumption of fixed degree at the new labels or fixed price ratio of a raw constituent is required.

Applying the same vertex-cover argument to the bipartite Q links from Y to H_1 gives

    matching(Y,H_1) >= max(0, ceil(
                       (|Y|-B(h+1))/(B+1))).           (8)

Thus in a large genuinely cheap subbank of the high-degree stars there are linearly many **distinct actual additional target sites accessible through distinct chosen cheap slots**, unless the number of original high hub labels itself pays for that volume. This excludes absorbing all low endpoints into a small handful of labels via arbitrarily many bounded-price links, without pretending those links are bare. If the cheap subbank dropped some expensive leaves from the original Hall bank and those may be counted in H_1, subtract their number from (8) to obtain the count of truly new labels outside the original leaf bank.

Equation (7) also supplies the distance relaxation analogous to (6). For Y_j the leaves at Q-distance greater than j from H_1, let theta=B/(B+1). Then

    |Y_j| <= theta^j |Y| + B(h+1).                     (9)

Thus except for that explicit tail, the cheap leaves lie on actual bounded-length Q routes leading away from the original high hubs into the new label set. Expanding the retained slots to actual paths gives physical length at most jT. The matching (8), rather than the distance assertion, certifies distinct label arrivals.

For each matching edge y-h with h in H_1, retain its actual complete through menu D_{yh}; combine it independently with the original unit spoke y-w and the original arm A_w. This gives a private actual route from h to v with true menu

    D_{yh} + 1 + A_w,

missing the high hub z. Distinct selected y and h and private supports give an open-private family with common apex. If the additional link is bare, the route menu is A_w+2, which contains a genuine power by Pass 484. Other genuine slot prices need separate near-power tests; we do not claim a power for arbitrary D_{yh}, nor that these distinct h labels already close a cycle. This makes the physical third-incidence improvement available to the previous actual power/price projection rather than substituting synthetic connectors for the missing departures.

## Status and controls

[Controls](Pass-491-controls.js) check the actual degree and radius ledgers in 4,000 band-cut fixtures and 1,400 star-neighborhood fixtures; 5,000 independent access-support allocation fixtures verify the conflict degree and private fifth. They also test the subset expansion, vertex matching and distance-tail implications on finite numerical adjacency instances using a finite C chosen to verify the expansion assumption on that instance. These fixtures are not asserted dyadic-free (the sample arm deliberately has an internal square): they validate incidence, radius and matching implications only, not the inherited radius_N theorem or its numerical constant. [Receipt](Pass-491-controls.txt).

The substantive advance is a closure of the **bounded actual-price congruent rigid-band branch** at bounded exceptional count, without a degree hypothesis, and a lower bound on distinct affected anchors whenever the prices escape that cutoff. Large cheap parts must furnish actual connections to those dirty boundaries; the cheap star leaves must similarly supply distinct new labels instead of repeated short third contacts. A global finite T, a bound for arbitrary growing expensive slots/restorations, and an unrestricted vertex ceiling are still open. No new Lean claim is made.
