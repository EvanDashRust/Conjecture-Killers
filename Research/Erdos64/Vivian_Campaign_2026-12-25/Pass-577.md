# Pass 577 — exact power-path banks have a linear physical defect bill

30 December 2026 UTC. Attacks the fixed-exterior good bank of [Pass 576](Pass-576.md) in its **exact-menu** subcase. All marked pairs then have a real tree-distance model, even if the exterior has nonbridge blocks. Exact through-blocks themselves consume a number of actual bivalent sites linear in their through price. Combining these gives a quantitative lower bound on the number of distinct unmarked deficiencies. This is a physical defect charge, not an assertion that all qualifying exterior menus are exact.

## 1. A linear bivalent theorem for exact square-free through graphs

Let X be a finite simple connected square-free graph with distinct ports s,t. Require that **every edge belongs to a simple s,t path** and that every such path has the same length l. Let b(X) count its nonterminal vertices of degree two, and n its order. Then
~~~
               b(X) >= l-1,
               2 b(X)-(n-2) >= min(l-1,2).                 (1)
~~~
If X is 2-connected with at least three vertices, the stronger bounds hold
~~~
               l>=3,
               b(X) >= 2(l-1) >= l+1,
               2 b(X)-(n-2) >=4.                           (2)
~~~
Lengths count actual unit edges. The conclusion is independent of the one-defect minimum N. This is substantially stronger in the exact case than the [fixed two-spare step](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/fixed_two_spare_step.md), which requires only absence of differences one or two but yields a constant number of deficient sites.

### Exact 2-connected blocks have parallel branches

In a 2-connected X there are two internally vertex-disjoint s,t paths P,Q. Their lengths are l. No direct st edge can exist: otherwise l=1 while the other route has greater length. Also l cannot equal two, since P and Q then give a square. Suppose their open interiors were connected in X-{s,t}. Choose a shortest connector of positive length c between the interiors, missing both except at endpoints u in P and v in Q. Let a,b be the prefix lengths of P,Q from s to those endpoints. The two crossed s,t paths have lengths
~~~
                      a+c+l-b,     b+c+l-a.
~~~
They are simple, with the connector interior private. Both would have to equal l, implying c=b-a=a-b, impossible. Thus X-{s,t} is disconnected.

Every edge of a 2-connected graph belongs to a simple path between given distinct ports (two disjoint approaches from {s,t} to the ends of the edge suffice, including trivial ones). Every component of X-{s,t}, restored with the two ports and its incident edges, is consequently a smaller connected exact through graph of the same length l. There are at least two such parallel branches, each with its own open vertices and no cross incidences. Their nonterminal degree-two counts are exactly their contributions to b(X); their orders beyond s,t add.

### Induction through the block chain

For any connected through graph having all edges on s,t paths, its block-vertex incidence tree has no hanging blocks off the s,t chain. A nonbridge block on that chain has its two chain contacts as ports. Every path within it extends by fixed outside chain passages, so that block also has an exact through length. Each bridge has length one. Sum the exact block lengths to get l.

Induct on the number of edges. A single unit edge satisfies (1). For a 2-connected nonbridge, use its smaller parallel branches. The first bound sums to at least 2(l-1), which is >=l+1 since l>=3. For the potential F(X)=2b(X)-(n-2), parallel substitution is exactly additive over branches (the two terminals are not counted in n-2). By induction each branch of length l>=3 has F>=2, hence F>=4. This proves (2).

For a general chain let B be the number of nonbridge blocks, R the number of bridges, and r the number of nonempty runs of successive bridges. Thus r<=min(R,B+1). Each nonbridge block of length l_j contributes at least l_j+1 internal bivalents by (2). Within each run of bridges its internal junctions contribute one bivalent apiece, giving R-r. As all such sites are distinct,
~~~
                b(X) >= sum_nonbridge(l_j+1)+R-r
                     = l+B-r >= l-1.
~~~
For the potential, joining B+R blocks in series contributes -(B+R-1) for the newly counted nonterminal junction sites and +2 for each junction that actually is bivalent. In particular the bridge-run junctions give
~~~
          F(X) >= 4B + 2(R-r) - (B+R-1)
               = 3B+R-2r+1 .
~~~
If B=0, X is the unit path and (1) holds with F=l-1. If B>=1, the right side is >=2: for R<=B+1 use r<=R and 3B-R+1>=2B, for R>=B+1 use r<=B+1 and B+R-1>=2B. This closes the induction. No assumption about a maximum degree, circumference, or a uniform bound on individual parallel branch order is required.

## 2. Exact marked pair menus give a weighted tree, not just an abstract distance table

Let J be a finite connected simple graph and A a set of marked vertices with |A|>=3. Suppose every pair of distinct marks has precisely **one** attainable simple path length, and that length is a power of two (including 1 or 2). The latter assumption will be supplied by the good-bank property of Pass 576 in the exact-menu subcase. The uniqueness is an additional geometric hypothesis, not a consequence of that pass.

Use the block-vertex incidence tree of J, including actual cutvertex sites and noncut sites (the latter appear as leaf vertices at their unique block). In a block K, project any marked site onto its unique entrance in that block; if already in K, its projection is itself. For two marks with distinct projections p,q, every simple p,q path in K extends by fixed outside block-chain passages to an actual path between the two marks. Thus all such p,q paths have the same length.

There are **at most two distinct marked projections in any nonbridge block**. Indeed take a cycle through two projections p,q by 2-connectivity. Its two arcs are equal by exactness, so p,q are antipodal. A third projection r on that cycle cannot be antipodal to both. If r is outside the cycle, use two internally disjoint approaches from r to distinct cycle sites, missing the cycle until arrival, by 2-connectivity. A hit away from p and q would have to be antipodal to both, by fixing its approach and comparing the two respective arcs to p and to q. So the hits must be p and q. Their approach lengths a,b now satisfy a=b+half-cycle and b=a+half-cycle by exactness at r,p and r,q. Impossible. The bridge case trivially has at most two projections. This is the same antipodality principle used for the separate template obstruction in [no raw fan](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/no_raw_fan.md); here it is applied to actual marked pair paths.

Consequently the minimal subtree of the incidence tree spanning all marks has exactly two active contact sites per active block node. Replace each such block node and its two links by a weighted edge between the two actual contacts, its positive integer weight the exact through price of that block (one for a bridge). Call the resulting weighted tree T. Every marked pair distance in T is **exactly** its unique physical path length in J, by joining one real passage in every visited block. No edge in T is asserted to be a single physical edge unless it is a bridge. Only the metric and the explicit block decomposition are used.

### Marked power metrics have at most one internal marked vertex

If a mark m lies between distinct marks x,z in T, both distances from m to x,z are powers, and their sum is a power. Thus they are equal to some D, and m is their midpoint. For any other mark w, at least one of the routes w-to-x or w-to-z passes through m (consider the projection of w on the x,z path). Its distance is d(w,m)+D; both d(w,m)>0 and D are powers. Their sum can be a power only if d(w,m)=D. Hence **all other marks lie on the same radius-D sphere around the marked center m**. All such marks are leaves of the marked Steiner tree, and m is its unique internal mark.

If no mark lies internally on a path connecting other marks, all marks are Steiner-tree leaves. Their distances are an ultrametric: if one side of a marked triangle were uniquely largest, as powers of two it would be at least twice the next largest. The triangle inequality would force equality, the smaller two sides equal, and one marked vertex internally on the connecting tree path, contrary to the premise. Thus the greatest side is attained at least twice. All marks then have the same radius from the midpoint o of a marked diameter: for any mark w at least one of its distances to the diameter endpoints equals the diameter, and in a tree their maximum equals half the diameter plus d(w,o).

Define D_min to be the least marked-pair distance. In either case each leaf mark has a pendant chain up to the first branch vertex of T (or up to the unique internal marked center if reached earlier). These pendant chains are mutually edge-disjoint and each has metric length at least
~~~
                              ceil(D_min/2).                (3)
~~~
For a branch before the equal-radius root, there is another marked leaf in a different outward branch at the same radius, giving a pair distance twice that pendant length. A chain reaching or extending past the root is at least the radius, already >=D_min/2. The internal marked-center case also covers two marked leaves on either side of that center, with each chain ending at the center. All chain lengths count full active-block weights and are integers. There are at least |A|-1 leaf marks.

## 3. Charge the pendant lengths to actual unmarked deficiencies

Now use the actual exterior J of Pass 576, or any connected simple dyadic-free graph J of order **strictly below** the one-defect minimum N satisfying the exact-power-pair hypothesis of §2, and with every mark having degree at least two in J. Let
~~~
                Z = {v in V(J)-A : deg_J(v)<3}.
~~~
Then the following is a physical consequence:
~~~
                 |Z| >= sum_leaf pendant lengths
                     >= (|A|-1) ceil(D_min/2).              (4)
~~~

We give the physical charging argument, including the low-degree comparison. An inactive branch of the block incidence tree attached to an active site w contains no mark, by definition of the minimal spanning subtree. If a nonempty such branch (or component joined only at w) had no low-degree site away from w in J, retain its physical graph together with w and all its incidences to this branch. Every internal site is full. If w has degree at least two, there is at most that one bivalent; if w is a leaf, prune it and there is again at most one bivalent. The result in either case is a nonempty dyadic-free comparison strictly below N, impossible. Consequently it contains a real unmarked site of degree below three in J away from w. Inactive branches at distinct attachment sites are disjoint. This is the same actual one-boundary order license as the ordinary block comparison; no mark is copied or identified in this step.

Take one active nonbridge block K of weight l between its two projections. By (2) at least l+1 other actual vertices are bivalent in K. None is a marked projection. If such a vertex w has degree two in J, it is itself in Z. Otherwise it has a nonempty inactive attached branch at w, since it is not an active projection. Apply the preceding charge. Thus this one block supplies at least l+1 distinct unmarked low sites, private from those assigned to the other active blocks. This uses the stronger exact-path bivalent estimate rather than just demanding three internal bivalents to avoid a close step.

Consider now a pendant chain in T from its marked leaf x to the stopping point defined in §2. Let it contain R active bridge edges and B active nonbridge edges of weights l_j. A run of r consecutive bridges has r-1 internal actual vertices, unmarked, with degree two in T and no incident active nonbridge. Each is either itself low in J or has a nonempty inactive branch that charges one unmarked low site. If the pendant chain starts with a bridge, its marked leaf x also must have an outside incidence, since deg_J(x)>=2. Charge one low unmarked site in that inactive branch. Do not charge the terminal branching or marked-center point at the other end.

For g bridge runs the number of charges of this chain is at least
~~~
             sum_nonbridge(l_j+1)+R-g+1_{first edge bridge}
             >= sum_nonbridge l_j + R .
~~~
Indeed if the first edge is a bridge then g<=B+1; otherwise g<=B. The right side is exactly the pendant metric length. The open pendant chains are edge-disjoint in the active tree, so no active block is used twice. The marked leaf charge, internal bridge-run charges, and interior bivalent charges in active blocks concern distinct attachment sites. Their private inactive branches are disjoint from each other and from the active interiors, even when two chains stop at the same branch vertex. Thus summing counts actual different members of Z. This proves (4).

For example if the actual slot menus forbid good-base power paths of price one and two, then D_min>=4 and (4) requires **at least two private unmarked deficiencies per leaf mark**, except for the possible one marked center. Even D_min=1 requires at least one distinct low unmarked site per leaf because pendant weights are positive integers.

This is a direct geometric way to rule out an exact-bank branch in a bare region having only a few non-good y bases or external marks. It is not valid just from the statement that there exist some power paths of mutually comparable prices: exactness of the full pair menus is essential to the block projection and linear bivalent proof. Nor may we replace |Z| by |S| before accounting for every degree loss when removing the slot bank. In a general host's receiver-deleted J, there may be very many additional deficient sites, in particular other y attachments, and inequality (4) is a necessary charge, not automatically a contradiction.

## 4. Density of nonexact pairs or small powers when the total defect budget is limited

There is a useful version when not all the bank's pair menus are exact. Suppose A is a k-site marked bank of degrees >=2 in a fixed dyadic-free exterior J below N as above, and each pair has some actual power path, as in Pass 576. Let z be the **total** number of low-degree sites of J (including marked low sites). Set any positive integer target D_* and form a graph on A, putting an edge when either:
* the full pair menu is nonexact; or
* the pair menu is exact but its unique power is smaller than D_*.

Any independent subset S of size>=3 has exact power metric with D_min>=D_*. We can apply (4) with S as its marked set, since its sites have degree >=2, all pair paths are still computed in the very same J, and the low sites outside S are at most z. Thus
~~~
       alpha(pair graph) <= max(2,1+floor(z/ceil(D_*/2))).
~~~
With this right-hand side denoted by a, the random-order independent-set bound gives at least (k^2/a-k)/2 edges when positive. In particular if z=O(k) and D_* grows, one gets an increasing average-degree obligation for actual pair variation or small power paths. If the original same-type slots forbid all powers below D_* in this y-deleted exterior (e.g. the exact price test T_power+A+A would hit a dyadic for each such power), the obligation is entirely on nonexact pairs. D_* can be chosen by a finite exact spectrum test for a real type, not by a claimed generic interval of raw prices.

This density charge is separate from the pair-removal amplification in Pass 575. It is a test on the **fixed** receiver-deleted J. A good-bank power path in J need not be the two-test witness of Pass 576; the latter may still visit y in the larger exterior. Therefore the new nonexact pairs are not automatically difference-one/two switches. We have not proved a comparable linear deficiency charge when pair menus are narrow but contain more than one price or have only local congruences modulo g>2.

## 5. Independent controls and next target

[check_pass_577.js](check_pass_577.js) independently constructs and enumerates terminal paths in 500 exact series/parallel through networks and 434 further explicit parallel networks, largest order 34, verifying bivalent, potential, and exact through-edge conditions. It also checks arbitrary synthetic square-free graphs from 2,400 small graph samples, including 18 satisfying the exact all-edge-through assumptions. These graphs may contain octagons: the exact bivalent lemma only needs square exclusion. No minimum counterexample is asserted.

The same control enumerates all 18,247 labeled trees on three through seven sites and 1,720,408 marked subsets of size at least three. There are 262,672 exact power-metric sets (211,823 marked-center cases and 50,849 leaf-only cases), with 638,716 pendant checks. The 36,150 sets satisfying the full-tree marked-degree guard also satisfy the exact unmarked defect budget. [Receipt](check_pass_577.txt). These small checks verify the geometric identities; they do not evaluate the one-defect comparison or the actual exterior of a minimum.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. The next target is to extend the exact-through charge to menus with restricted spread or local modulus, or exploit the dense nonexact-pair obligation using real disjoint supports. The unrestricted ceiling remains open.
