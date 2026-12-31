# Pass 659 — Robust geodesic activation, clustered damage, and a one-sided nested bank

31 December 2026 UTC. **New conditional metric and service consequences; no unrestricted circumference or order ceiling.** Mabel's new [geodesic activation and rounded-four commit 3ec8d828](https://github.com/EvanDashRust/Conjecture-Killers/commit/3ec8d828276f93eb5b6ad65f56c89ade8da85a81) proves a diameter bound in genuine ordinary logical openings and a no-lower-window classification in a separate rounded-demand comparison. This pass extends the former to arbitrary damaged connected subgraphs and paths with prescribed access and controlled intrinsic distortion. We use Mabel's one-contact lemma and marked slot loss as hypotheses, not independent reproofs of them. Clarence and Eastern heads unchanged at 83e9975 and 55ced8d.

## 1. Context and metric statement

Use G=R-e, a rigid opening in a genuine ordinary derivation strictly below the one-defect minimum N, with R simple 3-connected, marker ends s,t, physical slots kept as in the original opening, starting width w, and maximum opened marker-free logical circumference M. Enlarge w>=1, M>=3. For fixed eta>0 write

    U=1+w+M^(1/2+eta).

Mabel's geodesic activation §1 gives log(2+|G|)=O_eta(U), using logical volume. Its §2 gives a constant rho=O_eta(U) with this precise property: if a connected open part D of G has all its outside neighbors in F union {u}, F contains s,t and misses D and u, u touches D and has some marker approach outside D, then d_G(u,F)<=rho. This is a statement about the original G, independent of the number of F contacts. We also use the fixed-slot marked bound B_J and the arbitrary-path clipped-price budget from width_rank_budget §2,

    sum on nonbare edges of a simple logical path Q of min(slot maximum,w) <= C0 w.      (1)

Now take **any connected subgraph H of G**, edges genuine and possibly very sparse. Let Z include every H vertex with a missing incidence of G and any marker-end vertices in H. There is no bound on missing degrees, only on the following possible ways to pay for Z.

Choose a path P in H starting at a such that at least one marker end has an approach to a meeting H only at a (a trivial approach allowed). In particular such a root a exists in every nonempty H by taking a first hit of H along a marker approach in G. Suppose P is intrinsically quasi-geodesic:

    |i-j| <= kappa*d_H(P_i,P_j)+alpha       (all i,j),                 (2)

where kappa>=1, alpha>=0; genuine H geodesics are kappa=1, alpha=0. Let Z be covered by groups Z_l of finite intrinsic H-diameters delta_l (partition is enough; no disjointness required of the cover). Then, for every fixed J>=1, there is an integer m_J=O_eta,J(U) and D=ceil(kappa*m_J+alpha)+2 for which

    |E(P)| <= 4D [ 2 + C0*w/min(J,w)
                  + sum_l {1+floor((4D-1+kappa*delta_l)/(4D))} ].      (3)

The entire dependence on mark count inside a group is replaced by its intrinsic diameter. In particular for geodesics and singleton marks the diameter consequence is

    diam(H) <= C_eta U (1+w+|Z|),                                     (4)

and, much more generally for grouped marks,

    diam(H) <= C_eta [ U(1+w+#groups) + sum_l delta_l ].               (5)

The latter follows by rooting at a and joining two arbitrary H vertices through a using shortest paths. The factor two is absorbed in C_eta. For H=G, this recovers the order of Mabel's unrestricted logical diameter bound; for a damaged H it does not add a factor w to the damage term.

## 2. A local activation confined to an undamaged H tube

Fix J. Let B_J>=1 be a sufficiently large constant in the marked slot bound for real slots of maximum at most J. For explicit choices, take an integer m=m_J at least

    20 [1+rho+B_J+log(2+|G|)/log(1+1/(2B_J))].

This is O_eta,J(U); it is not an evaluated universal integer. Define D as above. Let I consist of 2D successive vertices of P missing its two endpoints. Let B be the closed radius-m neighborhood of I in the **intrinsic H metric**. Assume d_H(I,Z)>m. Then all sites in B are undamaged and omit s,t. We claim that either I carries a slot above J or there is a proper P-ear in B, with both tips in I, carrying a slot above J. (A chord counts as an ear.)

Proof by contradiction. Set

    F = (V(G) minus B) union (V(P) minus I) union {s,t}.

G-F is an actual region of H, since every B site retains its entire original G star. Let K be the union of all actual I-to-I paths between distinct sites in G-F, including I itself. All slots of K are at most J: split each such path at its consecutive I visits, which gives either original consecutive path edges or proper P-ears in B. This uses complete original physical slots only. In G-F adjoin a formal apex adjacent to I to see that K plus the extra incidences is the block through the apex. All incidences through I belong to one block since I is a path; any edge in that block belongs to a cycle through the apex, hence a real I-to-I path after the apex is omitted. Every G-F edge between two K sites belongs to that same block, hence to K. Every off-core component touching K therefore has exactly one joint.

Let D' be such a component with joint u. Its exterior neighbors in G are in F or at u. A marker approach to u avoiding D' is available: inside K reach I, follow P backward to a, and take the original exterior approach. K is disjoint from D'; the rest of P is in F or I, and the approach misses H except a. Thus Mabel's one-contact lemma gives d_G(u,F)<=rho, with no separate charge for the number of exterior contacts. The other possible missing incidences of K go directly to F and are at distance at most one. Neither marker end lies in K, so this conclusion accounts for every missing original R incidence.

Let c be a middle vertex of I. Any path from c to F in G follows H until its first F visit (all earlier vertices are undamaged in B). If the last vertex is outside B, its H distance from I exceeds m. If it hits P outside I, their index separation from c is at least D, so by (2) its H distance is at least (D-alpha)/kappa>=m. The marker ends are excluded by the same safe-tube premise. Hence d_G(c,F)>=m. Every vertex of K within K distance floor(m/5) of c has its full R star in K, since its G distance from F is at least m-floor(m/5)>rho.

Write b_i for the size of the K ball at c of radius i. Retain that ball and its immediate next layer, marking precisely that layer. All inner sites have full stars and carry complete bounded-price slots; the marked comparison therefore applies:

    b_i <= B_J(1+b_(i+1)-b_i)      (i<floor(m/5)).

The initial path I supplies b_i>=2i+1 for these i. Once b_i>=2B_J, growth is at least a factor 1+1/(2B_J) per step. By the displayed choice of m this exceeds |G| before floor(m/5), contradicting the logical volume bound. This proves the claimed local activation. Constants may be increased to absorb small balls or larger marked-slot constants; all are independent of H and its damaged degrees.

## 3. Paying for damaged clusters and simultaneously activating a path

Starting at index one on P, place the intervals I of 2D vertices with stride 4D until they no longer fit off either endpoint. There are at least |E(P)|/(4D)-2 such intervals. Their **whole H tubes** of radius m are disjoint because two sites of different intervals have P-coordinate separation at least 2D+1, which exceeds 2*kappa*m+alpha. This uses (2), not an assertion of ambient G isometry.

Mark group Z_l disqualifies only intervals at H-distance <=m from it. If the first and last such intervals have stride-index difference j, actual I sites of the two intervals are at H distance at most 2m+delta_l (use two sites in Z_l). Their coordinate difference is at least 4Dj-(2D-1). By (2),

    4Dj-(2D-1) <= 2*kappa*m+kappa*delta_l+alpha
                    <= 2D+kappa*delta_l,
    j <= (4D-1+kappa*delta_l)/(4D).

Thus at most 1+floor((4D-1+kappa*delta_l)/(4D)) intervals are disqualified by that group, even if it contains unboundedly many marks. In the singleton case it disqualifies *at most one*. Union bound suffices for different groups; they need not be separated.

Every other interval gives a slot above J by §2. Retain the original section if it already carries the slot; otherwise substitute the actual proper P-ear in its place (replace the subpath between the two actual tips, not the whole interval). All substitutions can be made simultaneously, since interiors miss P and their whole tubes in H are pairwise disjoint. The resulting single simple logical path in the original G uses at least one distinct nonbare slot above J per good interval. The charge in (1) is at least min(J,w) for each. That proves (3), and hence (4),(5). No marker-route lift of this altered path is required beyond the upstream arbitrary-path bound (1). For J=1 the singleton estimate is O(U(w+|Z|+1)); for groups it is O(U(w+#groups+1)+sum delta_l). The extra additive alpha or factor kappa in (2) is paid only explicitly in (3).

Two direct specializations:
- After deleting f logical edges, every connected remaining component has at most 2f missing-incidence sites, plus the possible two marker ends. Thus its diameter is O_eta(U(w+f+1)). After deleting vertices with summed original degrees d, one may instead pay d, or use (5) to pay for intrinsic clusters of surviving neighbors of each deleted vertex. This handles high-degree deletion only if those neighbors can be clustered intrinsically in the surviving graph; it does not replace intrinsic diameter by distance through the deleted site.
- For one deleted hub y, G-y is connected (R-y is 2-connected, so deleting marker e if present leaves a connected graph). Apply (5) with one group of all surviving neighbors of y, and singleton marker ends. Then diam(G-y)=O_eta(wU+U+diam_(G-y)(N_G(y))). Thus the whole-deletion metric problem reduces precisely to the intrinsic neighbor cluster diameter. Mabel's local neighbor connectivity (§5) is not a bound on that intrinsic diameter.

## 4. Multi-region activation budget for actual retained linkages

The proof also gives a useful packed form. Suppose one actual simple logical path Q contains ordered subpaths P_i, each with (2) in its own connected region H_i and a real marker approach to its first endpoint avoiding H_i otherwise. Require the H_i pairwise vertex-disjoint and Q outside P_i to miss H_i. Let m_i and D_i be the above constants (the fixed J_i may vary); let beta_i be the sum of the disqualification counts in (3) for its actual groups of damage. Then

    sum_i min(J_i,w) [ |E(P_i)|/(4D_i)-2-beta_i ]_+ <= C0 w.        (6)

Indeed each region supplies at least the indicated number of good intervals (rounding can harmlessly enlarge the integer count), and all the substitutions on all regions give a single actual path Q' with distinct above-J_i slots. Charge it by (1). This pays for actual routed sections, not a sum of separately chosen terminal witnesses. In particular if a long retained route runs through many private geodesic shelves with few small intrinsic boundary groups, their total length is limited by the joint width budget, not by charging w independently at every shelf. What remains to exploit this in the nested case is a construction of such private regions and their actual damage clusters from full stars.

## 5. A direct stronger one-sided bank at the large-gap front

Retain Mabel's gap_lamination actual upper path P of m_P logical edges with no strict saving 1..g-1. Take a subpath X of length between g/40 and g/20 (rounding constants are harmless), away from trivial sizes, and set F_P=V(P) minus V(X). X is geodesic in H_X, the component containing X of G-F_P: a shorter route between its ends would substitute for X and save strictly between zero and g. Its subpaths are also H_X geodesics. Let r be an integer thinness radius O_eta(U), enlarged to at least one. Assume g/r sufficiently large.

At each of Omega(g/r) centers along X, spaced at least 30r and more than 2r from its ends, Mabel's conditioned thinness gives a path of length <=r to F_P or an end of X. It must hit F_P before an end by H_X geodesicity. Stop at its first F_P visit; its prefix is in H_X and is within H_X distance r of its own center. Prefixes for different centers are therefore disjoint before F_P, because X is H_X-geodesic and the centers are 30r apart. Trim at the last X visit. The resulting genuine P-ears have pairwise private open interiors, source tips on X separated by at least 28r, length <=r, and target tips outside X. Target sites may repeat arbitrarily. Each ear's span must exceed g+r_ear, or more precisely be >=g+its own length, by the positive-saving test (the span is large here: the center is more than 2r from X ends and the source tip is within r of its center, so span>r or at least > its own length with the stated integer margin).

Divide P into J=ceil(10(m_P+1)/g) coarse bins as in Pass 658. The above single source interval has diameter <g/10. Some receiver bin contains

    t = Omega( g^2 / (r m_P) )

of these arms (using g<=m_P). Its targets all lie on one side of X; indeed each target differs from its source coordinate by at least g, and both X and the receiver bin have diameter <g/10. In this same source/receiver pair, the target positions are **weakly decreasing** as source positions increase. If two distinct targets were in the same order, those two ears interlace; replace the two outer P gaps, traverse the middle in reverse. The source gap is at least 28r, inserted ears cost <=2r, and total removed gaps <=g/5, giving a forbidden positive saving. Repeated target positions cause no such inference, and are left in the bank.

Partition this receiver bin into consecutive small bins of diameter at most 10r (use blocks of 10r+1 vertices). If b of them are occupied and mu is the largest load of one such bin, b*mu>=t. At least b/3 occupied bins lie in a common bin-index class modulo three. Choose one arm per such bin; target separations exceed 10r, source tips already separated, and all sources and targets are at least g-O(g/10) apart. This gives b/3 fully separated, private nested ears of Pass 658's type. Alternatively there are mu private arms into one receiver interval of diameter <=10r, with all source tips different. In particular max(b,mu)>=sqrt(t), and the quantitative tradeoff b*mu>=t is preferable to asserting the alternative at fixed exponent. If mu arms are collected at one compact interval, their penultimate sites next to the target are **mu distinct damaged sites of H_X**. Each is within r of its own source measured in H_X. By H_X geodesicity, the intrinsic H_X diameter of this marked group is at least

    28r*(mu-1)-2r                                                     (7)

when mu>=2. So the target's ambient short interval does not imply an intrinsic short cluster after it is removed. This is a concrete obstruction to incorrectly paying only for receiver-label count in (5). It locates a new target for routing: shorten the intrusive neighbor groups, or find genuine alternate paths through other labels to break the nested stack.

The linear one-sided bank follows directly from Mabel's new thinness premise; the weak target order, compact receiver dichotomy and intrinsic-damage tradeoff are the additional combination with the previous gap analysis. We do not assert independence across different X sections. Nor do we claim that a single crowded receiver or pure nested pair forces a small gap by itself.

## 6. Independent controls and scope

The attached JS tests geometric steps on 440 generated original/remaining graphs, using 440 rooted geodesics and 53 distorted simple paths. Full-star safe tubes, true metric lower bounds, explicit core construction compared against direct I-to-I path enumeration in small tubes, unique joint and marker approach, clustered bad-interval counts, and actual ear substitution are checked. Fixtures are not assumed dyadic-free; no test executes original repository programs. The local slot bound, one-contact bound and arbitrary-path price budget are inherited written implications, not proved by finite samples. Exact control receipts: 495 intervals, 147 safe tubes, 146 direct core comparisons, 144 off-core joint checks, 415 damage-localization checks, 2,019 cluster checks, 122 independent ears and 72 actual combined paths.

Mabel's independent new rounded-four theorem works for c<=4 at all actual degrees **with strict lower-window absence as an extra premise**. It classifies triangle and two triangles sharing a site or joined by a bridge; simultaneous forest-path deletions preserve a window cycle at the rounded minimum as stated there. Do not confuse this with the unrestricted c>=3 conjecture or actual n ceiling. The new diameter result and our robust extension are conditional on genuine ordinary comparison and the unresolved scale M. Next use (6) on actual nested-stack regions if their damage is intrinsically cheap, or exploit (7) to find another label and produce a route with a small strict saving. No unrestricted solution claimed.
