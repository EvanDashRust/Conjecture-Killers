# Pass 881 — Leviathan: one shared physical template star gives a genuine order contradiction

Pass 874's literal one-hub branch gave a strict contradiction if a single affordable full-star two-terminal template could realize only prices in a true exterior menu. Passes 875–880 have since produced genuine disjoint gate-to-hub arms, often with many hub labels and no bound on compatible excursions within the selected union. The following **single shared star**, rather than separate copies of exterior banks for all possible pairs, gives a strictly smaller admissible graph whenever an exact price and order condition is met. It handles arbitrary excursion packing and actual hub incidence multiplicity. The remaining issue is fitting the template prices, particularly when inherited exterior debt makes the available interval narrow relative to its lower endpoint.

## 1. A physical family and the necessary avoidance condition

Take true vertex-minimal one-defect H of order N, with a finite family of m disjoint nonempty ordinary regions O_i, each inside H, with exactly one own gate v_i and one or more actual hub labels from a common set S, |S|=t. Gate names are distinct and disjoint from S; ordinary interiors miss all gates and hubs and one another. All ordinary stars remain present with their true contacts, except the original at most one defect over the whole family. Each gate has at least one retained incidence to its region. There are no edges between labels in the retained tests. This is the actual family setting of Passes 875, 877 and 878. Let b_{ih} count **actual incidences**, not just adjacency of names, from region i to hub h.

For a selected set I of regions write G_I for the union of their actual open tests on their true gates and used hubs. For distinct gates v_i,v_j with i,j∈I, let E^I_{ij} be a set of lengths of actual simple exterior paths between them with:

* ordinary interiors missing every O_l, l∈I, and all used S sites;
* interior missing each other selected gate whose retained degree in G_I is at least two.

A selected gate of retained degree one cannot occur internally on a simple gate-to-gate path in G_I, so exterior paths may visit such other gates. No need to realize E^I_{ij} simultaneously for different pairs.

The second condition matters. A prior exposure bank can pass other old labels; simply knowing its ordinary part is outside the selected components is **not** automatically sufficient if an internal path of G_I also visits one of those labels. The condition holds, for example, when all the selected gates are ordinary sites of different removed cheap-class hulls, each exterior is formed by the two own fixed approaches inside those distinct hulls plus a path outside the entire parent U. It also holds if all other gate labels have degree one in G_I. In a particular selection we can check only the necessary strong avoidance guard, not invent disjointness of exterior routes.

## 2. A true incidence 3-core and sparse support

We seek a selection with every used hub of retained degree at least three in G_I. An arm may use many hubs or have many edges to one hub.

Repeatedly take a hub with total remaining incidence count less than three and discard **every remaining region incident there**, removing that hub from the list. There are at most two such arms discarded at each step (a nonempty contact counts at least one genuine edge). At most 2t arms are discarded. At termination every still used hub sees at least three actual incidences among the surviving arms. If m>2t+2, at least three distinct arms survive.

For each still used hub choose at most three surviving arms whose summed incidences to it reach three. Union these choices and if necessary add arbitrary surviving arms to have at least three. Thus there is a selection I with
$$\boxed{3\le |I|\le3t+3,qquad
             \deg_{G_I}(h)\ge3\text{ for every used hub}.}$$
We count edges to repair degrees, so three incidences may be supplied by just one arm. Selecting the union does not remove any incidences of a chosen arm. The discarded hub sites are not used in those arms by the peeling rule. If m>2t+3, we can first omit **any one nominated arm** and perform exactly this argument on the rest. This observation will let us compare the order of the huge individual region against one affordable template star, not only the total order of a family.

This is a finite incidence argument, with no density, local packing or BC assumption.

## 3. A single shared star: exact smaller-order contradiction

For each selected arm i, copy a finite simple connected dyadic-free **two-terminal branch template** T_i with actual distinct terminal ends, all internal vertices of degree at least three. Identify one end with the actual gate v_i and the other with a **single common new vertex z**. Copies have fresh ordinary interiors and are otherwise disjoint. All gate degrees after this addition must be at least three (choose each template terminal at v_i with sufficient degree). The new center has degree at least three since there are at least three templates, each with a positive incidence at that end. The original used hub degrees qualify by §2. All remaining original ordinary stars qualify except the original possible defect. Allow no new internal low sites. All edges are simple, with no duplicate edge at a shared endpoint (each branch has its own gate and its own interior).

Denote by M_i the entire true set of terminal-to-terminal prices in T_i. Assume for every distinct i,j∈I
$$\boxed{M_i+M_j\subseteq E^I_{ij}.} \tag{1}$$
This is an independent pairwise menu-containment test on the actual copied templates. We do not assume that different exterior choices can be installed together.

Then the new whole graph G' is dyadic-free. Here is the exact physical reason.

* Every simple cycle wholly inside the original G_I is an old cycle. Every simple cycle wholly in the copied star is in a single copied branch: a circuit visiting two branches without using the original graph would have to repeat their sole common vertex z. All internal template cycles are dyadic-free by hypothesis.
* A simple cycle meeting both parts can use only **one cross passage of the star**. Its maximal nontrivial template portion must connect two distinct gate labels (returning to the same gate while also using the original G_I would repeat a vertex). It must visit z to pass between different branches. A simple cycle visits z once, so there are precisely two branch passages and one simple actual original path between their two gates. A cycle cannot use some extra branch internally and return through its own gate without repeating a vertex.
* That original path may visit arbitrarily many hubs, residual components and even other gate labels; any visited other gate must have degree at least two in G_I. The precise exterior guard in §1 now ensures that an actual exterior path of the same summed template price, available by (1), has interior disjoint from this original path. Substituting it gives a true simple cycle in H of exactly the quotient cycle's length. Thus no dyadic can occur.

No compatibility of separate bank paths has been assumed. This is stronger than using a disjoint template copy for each matched pair: a star ensures that **every** mixed simple cycle uses just one actual exterior-menu replacement. It works at arbitrary excursion packing, not only in the packing-one case of Pass 874.

The contradiction follows whenever its physical order is strictly smaller:
$$\boxed{|V(G_I)|+1+\sum_{i\in I}(|V(T_i)|-2)<N.}\tag{2}$$
The copied templates' two ports are the preexisting gate and common z, and all other vertices are charged. H is a true vertex-minimal one-defect graph, so a strictly smaller admissible dyadic-free G' is impossible.

As a special zero-interior template one may use a single gate-z edge if every selected gate already has degree at least two. When true length-two exterior paths exist for every pair with precisely the above avoidance guard, the entire template-star cost is just one new vertex. For this regime any nominated omitted arm of order≥2 already gives the contradiction, provided the others have the required 3-core as above. This does not apply just because many original labels are close; the actual length-two exterior paths and gate degrees are necessary.

## 4. Explicit actual pole templates

Suppose a fixed actual dyadic-free ordinary pole P is available: two distinct internal bivalent ports, every other vertex full, order s, actual charged menu T obtained by adding one to its true terminal path prices. Put a=min T, b=max T, ρ=b/a. Such a pole is supplied by the bounded ordinary bank in Passes 816–817; no abstract menu is asserted realizable. The charges here use edges, not vertices of a path.

At each selected gate v_i use r_i≥1 disjoint copies of this pole, with the first port identified into v_i, consecutive poles joined by one actual edge, last port joined by one edge to new center z. There are exactly r_i joining edges inside that template, including its last edge to z; all poles' internal degree deficits are repaired (the old gate gets two actual incidences). The new center has one distinct incidence per branch. Internal cycles are exactly the individual poles' cycles. All terminal path prices are precisely
$$M_i=\underbrace{T+\cdots+T}_{r_i\text{ independent copies}}.$$
Its internal order is r_i s−1 (one old gate port; the new center is charged once globally). The exact strict budget (2) becomes
$$|V(G_I)|+1+\sum_{i\in I}(r_i s-1)<N.$$

If an actual complete exterior interval [l_ij,u_ij] is contained in E^I_ij, a simple sufficient integer system for (1) is
$$ a(r_i+r_j)\ge l_{ij},\qquad b(r_i+r_j)\le u_{ij}\quad (i\ne j). $$
The within-branch set can be gapped: only its actual inclusive extremal prices need fit the complete interval. Equivalently impose
\(\lceil l_{ij}/a\rceil\le r_i+r_j\le\lfloor u_{ij}/b\rfloor\).
All costs in this system are actual copied pole orders. The exact-menu variant of (1) can be less restrictive than its hull interval guard if the old pairs have discrete menus rather than a full interval.

For a common actual interval [L,U] at the selected pairs it is enough to set r_i=r=ceil(L/(2a)) and have 2rb≤U. In particular the readily checked sufficient margin is
$$\boxed{U\ge \rho L+2b.}$$
A large width alone does not imply this condition; the placement of lower endpoint L matters. For separably shifted real intervals [l+c_i+c_j,u+c_i+c_j], take r_i=ceil((l/2+c_i)/a), assuming c_i≥0 and r_i≥1. A sufficient condition for all these choices is
$$u-\rho l\ge 2(\rho-1)\max_i c_i+2b.$$
This explicitly charges the genuine shifts rather than silently restoring the positive signed surplus of an earlier bank.

If the whole actual bank menu (with the exact charged edge convention at the pair) comes from an even multiplicity multiset of ordinary poles, splitting that multiset into two identical realized serial subbanks gives an alternative **exact-menu** template even when the interval ratio has no strict slack. Put one actual copy of the half-multiset into each star branch. Each two-branch menu sum is the original full bank menu by independent physical choices. This variant applies only when that precise full menu is contained in all required actual exterior menus; no omitted join or one-edge translation is forgotten. An even count of labels or merely a common interval width is not such a menu identity.

## 5. What this really excludes

Suppose under the above actual exterior guard a common [L,U] is available for the full family, so it restricts to any selection. Assume the pole fit holds with r and all arms have transverse proper minimum at least D≥2. Since an actual path of length≥D uses at least D−1 ordinary sites, every omitted arm frees at least D−1 original vertices. If m>2t+2, choose the sparse degree-repair selection I of §2. A sufficient strict smaller-order criterion is
$$ (m-3t-3)(D-1)>(3t+3)(rs-1)+1. $$
The left side is genuine original ordinary order omitted; the right side is all newly created ordinary template vertices, with the common center paid once. Thus in this guarded regime one must have
$$\boxed{m\le 3t+3+\frac{(3t+3)(rs-1)+1}{D-1}.}$$
This is a true obstruction on the *number of physical arms*, not just on how large they must be. In particular if t≤2q from Pass 876, and L/D is bounded at a fixed affordable pole, then m=O(q+1) under the price-fit and avoidance guards, even for arbitrary individual detour ratios. It eliminates the many-cheap-class/concentrated-receiver branch whenever it also has a sufficiently broad genuine shared closure window.

Independently, if m>2t+3 we could first discard any nominated giant arm and then select from the others. Every individual original arm is therefore bounded in order by
$$\boxed{|O_i|\le (3t+3)(rs-1)+1}$$
under those same common-fit hypotheses: if a nominated arm alone freed more order than the complete copied star costs, the comparison would be strictly smaller regardless of how many other arms were omitted. This directly contradicts an arbitrarily large isolated residual with affordable actual exterior templates and enough other arms to cover the hub stars. No unknown receiver order is used in the template cost or fitted price condition.

More generally if the pairwise integer system can be solved only for a particular sparse 3-core selection, use (2) and its actual order; there is no reason to charge unused templates for all m² pairs or even for all m arms.

## Frontier

This is a direct noncircular minimum-order contradiction under explicit physical fit conditions, with a single shared template center, not a volume-pressure estimate or assumption of one independent excursion. It generalizes the Pass 874 one-template comparison to a true many-arm family and gives a finite upper arm count and individual-order cutoff in that branch. The real remaining problem is compelling an affordable exact-menu fit where the inherited exterior interval has debt comparable to its minimum, and guaranteeing the exterior avoids other used gate labels of degree≥2 when they are not ordinary gates in disjoint cheap hulls. In particular adding a long fixed Q tail can reduce the available exterior ratio below two; then the ordinary-pole template guard above fails and cannot be silently asserted. Reference-arm positive reserve or a different degree-qualified physical template is needed. The three edge-incidence peeling does not bound the original series-class length if arm counts are only comparable to a growing packing/hub count. **BC-WEAK, BC-STRONG, the dominant-receiver and full problem remain open.**

[Finite controls](check_pass881.js), [receipt](check_pass881.txt) check hub incidence peeling, sparse support repair, exact mixed-cycle geometry in copied star fixtures, integer price fits and strict order accounting. The small triangle test blocks therein only test cycle structure and are not asserted to meet the ordinary-pole degree hypotheses. The argument above uses actual full-star pole copies or verified physical templates.
