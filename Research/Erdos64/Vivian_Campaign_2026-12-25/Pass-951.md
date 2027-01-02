# Pass 951 — Leviathan: the physical low-hull quotient must pay for high-owner incidences

Pass950 localizes the first price above the original wide bank gap within one actual high owner. Even when the old labels are numerous and the original exterior bank itself is long, the *ordinary components of the low hull* have uniformly short internal distances and bounded path length. This yields a new exterior support budget and a concrete disjunction for the bounded-ratio high owner: repeated old-label conflicts that cause real damage, long low-hull quotient support, or many truly disconnected exterior contacts.

## 1. Ordinary low-hull geometry

Use the actual transverse low hull F of Pass950, with a>=2 the last low attained cross price and b>3a+2 the first high attained cross price. All old labels are included; every ordinary F site has a defining transverse witness of price <=a. By Pass915, every actual transverse proper path wholly in F has price <=a. Delete ALL old labels temporarily to form the connected ordinary components C of F. Actual same-color old-label paths need not have any bound.

Put

    L0=2a-4, Q0=2(a-2)^2+a-2.

Every such ordinary component has diameter at most L0 and every actual simple ordinary path in it has length at most Q0.

**Diameter.** Suppose a geodesic R inside C between v,w has length m>L0. Choose defining low witnesses through v,w. Of the two choices of opposite-color terminal tails (v to A and w to B, or vice versa), one has total length alpha+beta<=a because the sum of both choices is at most 2a. The ordinary parts of these tails lie in C. They are disjoint: an ordinary intersection would give a walk between v,w of length <=alpha+beta-2<=a-2<=L0, contrary to the geodesic distance. Their old-label ends have opposite colors, so are distinct. Take the last R-hit along each tail oriented toward its old label. Its position on R is at most alpha-1 from v, or beta-1 from w, by geodesicity; the remaining terminal tail avoids R internally and has length at least one. Both trimmed tails are disjoint. The R segment between these hits and the two tails form a true transverse proper path of length at least m-alpha-beta+4>=m-a+4>a, impossible.

**Simple path length.** Let R be any ordinary simple path of length m in C. On any defining low witness P, two consecutive R-hits in the order along R have R-coordinate gap at most a-2: otherwise replace the portion of P between those hits by the intervening R segment (its interior misses P), preserving the true old endpoints and gaining an actual proper path of length >a (there are at least two edges outside that inserted ordinary segment). There are at most a-1 ordinary P vertices. Hence the span of all its R-hits is at most S=(a-2)^2.

If m>2S+a-2, choose witnesses through the two endpoints of R. Their R-hit sets lie respectively within [0,S] and [m-S,m], disjoint. From the first/last R hit along each witness follow its two outer tails to its old labels, with no internal R hits. Form a vertex-capacitated directed network with one unit supply for each of the two disjoint R-hit clusters (arcs to the respective start hits) and unit demand at each old color. Old labels can only be entered and then reach their color sink; no physical R site can be used internally. The four actual outer tails give feasible half-unit routes: the two tails per witness do not meet except possibly at their common start, each old label has load <=1, and any other ordinary vertex lies on at most one tail from either witness. Thus the integral flow theorem supplies two disjoint actual exterior tails, starting in separate clusters and ending at opposite old colors, and avoiding all R sites internally. Concatenating with the physical central R segment gives a transverse proper path of length >=m-2S+2>a. Contradiction.

The two bounds are unconditional finite graph geometry under the stated induced low-closure hypothesis. They do not imply that the entire low hull has small diameter or order: old labels may link many different ordinary components.

## 2. Actual quotient support, without pretending a component is a physical vertex

Define J to have one node for each ordinary low component and one node for each original old label, with incidence if the label has an actual neighbor in that component. No other edges. For an actual retained contact x of a high owner, its representative in J is the component node containing x when x is ordinary, or its own old-label node otherwise. This quotient is used only to choose physical walks.

For any collection of k actual contacts whose representatives lie in the same connected J component, choose a subtree T joining all those representative nodes. Let e be its edge count, k_o the number of ordinary retained contacts. For every quotient incidence choose one genuine incident ordinary foot. Within each ordinary component, connect its chosen feet and the ordinary retained contacts by paths to one of those sites, each of length <=L0 from §1. Include the actual old-label incidence edges. The resulting actual subgraph lies wholly in F, connects all the requested contacts, and has at most

    (L0+1)e + L0 k_o

edges: summing ordinary component degrees in T counts e, so the number of required ordinary sites is at most e+k_o. Overlaps only reduce the count. In particular for a quotient path of length q between two representatives, the actual exterior path length is at most (L0+1)q+2L0, or use L0 if both contacts are in the same ordinary component. It avoids any chosen actual high owner Z outside F. Each original ordinary component carries actual paths only, not a zero-cost contraction.

For a disconnected collection, take separate such trees in its actual J components. A singleton group needs no edges. This establishes a genuine support upper bound, not a bound on the unknown quotient length. If a single high owner meets an ordinary component with many contacts, the cost of connecting those contacts is O(a) per actual contact even at arbitrary degree.

## 3. Exactly which pairs in a high owner can remain cheap

Let Z be an actual component outside F with at least one compatible pair of contacts (ordinary contact or opposite-color old pair), as supplied for the first high path in Pass950. Retain all its actual contacts M for now. For every pair other than two same-color old labels, the opposite-color two-fan lifts a proper Z path to a true old transverse path, and gives all its proper prices in [b-a,P], where P is the original maximum transverse price. Write d0=b-a. For any two same-color old labels x,y, even though their minimum may be tiny, their proper maximum is at most 2P: choose a compatible third contact r that is either ordinary or opposite color to x,y. Such r exists by the compatible-pair assumption unless x,y do not both occur. Connect r through the connected ordinary Z to its first hit on the interior of the x,y path (no intermediate labels), then retain its longer tail toward x or y. This is a real proper pair with one ordinary or opposite-color contact, of length at least half the old same-color path. Its price is <=P by the previous lift. Thus the only unrestricted same-color quantity is the minimum, not the maximum.

In particular an ordinary Z site with two or more actual F neighbors can have ONLY old labels of one original color among those neighbors, because every other pair would yield a proper passage of length two, below d0. This concerns distinct physical sites, not number of label names.

Form a conflict graph on the old members of M, joining two labels when they have proper minimum in Z below d0. All these edges lie within one original color. Retain all ordinary contacts and any maximal independent subset of these old labels. Do not identify labels: omit the unselected actual incidences. Since a maximal independent subset includes at least one old label of each represented color, the retained set has at least two members if M has a compatible pair. Every retained proper pair now has minimum >=d0 and maximum <=2P. Keeping a pair of old same-color labels with minimum >=d0 is legitimate; no exterior bank for it is asserted. Let m be the number of previously full-degree ordinary Z sites that actually become low from the omitted old-label incidences, and z_Z the inherited low count. This test has at most z_Z+m low ordinary sites and strict order <N.

If P<=R b for fixed R>=1, then its actual proper maximum/minimum ratio is <=3R since b>3a. The guarded connected-label detour theorem of Mabel II applies whenever all these retained representatives have actual exterior distance <=h via the low hull. Its conclusion gives, for C=C_(3R),

    m >= d0/C - 1 - z_Z - h.

In particular a bounded-ratio owner with all retained contacts in one ordinary low component (or old labels adjacent to that component) pays h<=2a-2, without using the original exterior bank length. At b/a growing and z_Z=o(b), this forces linear actual old-label deletion damage for **every** independent selection, unless the retained exterior is genuinely spread among distant low-hull quotient nodes. A selected test with no old-label conflicts needs no new damage; a locally supported bounded-ratio owner of that kind is eliminated. This is a guarded result, not an application of the connected-label theorem to merely cross-pair minima.

## 4. A stronger total skeleton charge using the actual exterior incidence theorem

Use the same independent selection (so all-pair minimum really >=d0 and all-pair ratio really <=3R). Let k_c count retained labels in connected J components containing at least two retained labels, and k_s count retained labels alone in their connected J component. For each nonsingleton group construct the actual connecting subgraph of §2; take T_j to be any quotient spanning subtree for that group, and e=sum_j |E(T_j)|. The union of supports, plus singleton contacts, is off Z. In the star-incidence quotient of Mabel II's [radial_exterior §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/d4afcbc8f3b136955d3666d575ef2952e6b52500/Research/Erdos64/work/mabel_ii/expansion/radial_exterior.md), exactly k_c spokes lie on cycles. This is because a star edge is cyclic iff its actual label is connected off Z to at least one other retained label. We use the finite exterior estimate (2), not its stronger ambient-order growth estimate (3).

If d0<A_(3R)(1+z_Z+m), we already have the degree-damage alternative

    m > d0/A_(3R) - 1 - z_Z.

Otherwise the exterior theorem, with its guarded inputs and actual all-pair ratio, yields for a constant C'=C'_(3R)

    d0 k_c <= C'[(L0+1)e + L0 k_c + k_s].

In particular at d0>=2C'L0 this implies

    (L0+1)e + k_s >= d0 k_c/(2C').

For a single connected exterior group with no singleton contacts, every physical quotient tree joining the actual retained labels must have at least d0*k_c/(2C'(L0+1)) edges, or the real degree-damage alternative holds. This is stronger than requiring a large diameter only: the amount of low-hull quotient support per retained label grows at least linearly with d0/a. For many disconnected groups the inequality explicitly allows private singleton labels; these cannot be silently charged as cyclic. This is a structural burden on the original physical low-hull support even if the high owner is remote from the initiating ball.

## 5. Scope, remaining branch and controls

Pass950's single-owner descent and §1/2 of this pass are unconditional finite inputs. Sections 3/4 use Mabel's guarded connected-label and exterior estimates, which are invoked only after an actual all-pair selection. The high owner can still have arbitrarily large P/b, mandatory damage under every independent old-label selection, or a long/disconnected low-support quotient. We do not infer a uniform class ceiling or universal growth from a large support bill. BC-WEAK, BC-STRONG and Erdős #64 remain open. A useful next attack is on the exact old-label conflict graph or repeated low-hull quotient components, rather than further increasing the remote owner's order.

[Controls](check_pass951.js) check ordinary diameter and longest paths inside actual induced low hulls, literal quotient lifting and edge budgets, long-gap physical selected-pair prices, and same-color contact-foot restrictions. [Receipt](check_pass951.txt). The artificial controls do not certify the named analytic estimates or the existence of a true minimum.
