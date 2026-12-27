# Pass 281 — Effective upper certificates for every fixed cubic radius; cross-layer price separation

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass changes the fixed-radius part of the upper vise from a noneffective existence statement into an exact, terminating (though potentially enormous) finite-certificate problem, conditional on the principal branch's written marked-law theorems. It also supplies a joint distance-tail certificate system and a physical cross-layer restriction. No new lower-order census.

## 1. The fixed-radius constant is computable, conditional on the written inputs

Use the actual unrestricted order minimum m, or actual one-defect order minimum N, with the comparison licenses of [ViseClosure](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/ViseClosure.md). Let U consist of cubic sites, all their neighbors in U union S, and every U-site within distance r of S. The degrees in S are arbitrary. For every fixed r>=1 there is a finite **computable** C_r and k_r so that at such a minimum of order greater than k_r,

    |U| <= C_r |S|.

The inputs used are the written [radius theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/radius_N.md), its [marked infinite block classification](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/many_ends.md), and the [all-gcd hyperfinite exhaustion](https://github.com/EvanDashRust/Conjecture-Killers/blob/9f84adc281a5c6d98447d4c605a90206b23498b3/Research/Erdos64/work/astra63/one_end_marks.md). This is not an independent proof of those deep inputs. The new conclusion is computable coefficients via rational finite certificates, not merely existence of a radius-dependent constant.

### No admissible stationary marked law at a fixed radius

Suppose a connected unimodular rooted marked graph F of maximum degree three has:
* degree exactly three after adjoining an external apex z at all marks;
* no dyadic in the augmented graph;
* all finite one-vertex comparison tests in the bare graph (every dyadic-free one-defect graph minus at most one vertex fails to embed);
* every physical site at distance <=r-1 from a mark in F.

A finite F is impossible. With one mark, F itself is a one-defect comparison. With two or more marks, F+z is a one-defect comparison whose deletion of z embeds in F. There is at least one mark by the radius premise. The marked block classification gives a unique one-ended infinite block and attached finite groups, and the all-gcd statement gives an exhaustion by increasing invariant sets V_j with finite components. No averaging over the external apex is used.

Let C be a component of F[V_j]. Its finite comparison is the graph containing C, its external neighbors in F, all F-edges incident to C, and the apex joined to marks in C. Take its boundary to be the external neighbors and z. Every C-site has full degree. A route of length <=r-1 to a mark either first meets the boundary or can append the apex edge. Therefore the finite written radius theorem gives

    |C| <= c_r (|N_F(C) outside C|+1).

The finite tests apply to C since they hold in the whole bare F. The graph fed to the finite theorem is a subgraph of F+z, not a completion adding arbitrary edges.

On the event o in V_j, let C_j(o) be its component. Each site x in V_j distributes its number of edges to F-V_j evenly among its own component. Mass transport shows

    E[1_{o in V_j} |edge boundary C_j(o)|/|C_j(o)|]
      = E[1_{o in V_j} d_{F-V_j}(o)] <= 3 Pr(o outside V_j).

The last inequality follows by counting oriented crossing edges in the other direction. Distinct external neighbors are bounded by the edge boundary. The increasing exhaustion and connectedness imply |C_j(o)| tends to infinity almost surely, once o enters V_j. Bounded convergence now contradicts the displayed finite radius inequality, after division by |C_j(o)| and averaging. This route makes explicit why arbitrary unimodular laws, not just limits of actual finite hosts, are rejected. There is no assumption that an arbitrary unimodular law is a limit of finite graphs.

### Finite rational type program

For integer R>=1 enumerate the finite set T_R of isomorphism classes of rooted, marked, induced R-balls in graphs of maximum degree three; to enumerate, list all connected simple graphs on at most B_R=1+3(2^R-1) vertices, root eccentricity <=R, and all Boolean marks. Including extra types that do not extend to an infinite graph is harmless. Canonicalization is by finite permutations. Put P_R equal to the largest power of two <=2R+2.

A type is good if all the following finite conditions hold:
1. For each site at distance <R from its root, bare degree plus its one-bit mark is three.
2. Each site at distance <=R-r+1 from the root has a mark within r-1 in the ball. If the tested region is empty this condition is vacuous.
3. No dyadic bare cycle of length <=P_R lies in the ball; and no physical simple path of length p-2 between distinct marks lies there for dyadic 4<=p<=P_R.
4. No graph W of order <=R, minimum degree at least two and at most one bivalent, dyadic-free, embeds after deletion of zero or one of its vertices as a (not necessarily induced) subgraph of this ball. This can be tested by finite graph enumeration and injective maps. Disconnected images after deletion are permitted.

For every t<=floor(R/2) and every isomorphism type of a marked t-ball with a second designated site at distance <=t, define an indicator h(F,u,v) that the t-ball around u with designated second site v has that type. Add the integer row

    sum_a x_a [sum_v h(a,o,v) - sum_v h(a,v,o)] = 0.

Both sums can be evaluated from the rooted R-ball: in the second sum the t-ball about v is inside radius 2t. Rows are precise local mass transports, not just degree balance. Add x_a>=0, sum x_a=1, and x_a=0 for every nongood type.

If these programs were feasible for all R, projecting to smaller rooted balls and taking a diagonal subsequence of their distributions would give a consistent all-radius law. This uses only compactness of finite probability simplices. Consistent rooted balls assemble a locally finite connected rooted graph by compatible isomorphisms (finite branching). Each local constraint passes to the limit: any finite violation occurs inside some finite ball, including a disconnected embedded comparison. All mass transports hold: the rows give equality for every distance-bounded cylinder indicator on ordered pairs; extend first to bounded measurable functions by the generating cylinder algebra and then to arbitrary nonnegative transports by monotone convergence, including truncations of pair distance. Thus the limiting law is unimodular. It contradicts the preceding no-law result.

Consequently there is a finite R with infeasibility, and a search of R=1,2,... using exact rational feasibility **terminates** on the written dependencies. No appeal to a rate in a subsequence argument is needed. It is possible to use only rational arithmetic, for example finite basic-feasible-solution enumeration of each bounded simplex. For that R relax x_a=0 for nongood types and minimize their sum. The optimum delta_R is positive and rational (compactness and rational LP vertices). Enumerating the same finite rational polytope or using an exact LP dual returns delta_R. The dual certificate can be verified by a nonnegative combination of integer rows after clearing denominators.

### Converting the certificate to one actual finite host

Let F=G[U], mark each vertex seeing S. Before folding, for each p=2,4,...,P_R take a maximal internally disjoint packing of actual p-edge S-S paths with distinct endpoints and interior U. At the actual minimum their fixed-price pair graph is simple and 2-degenerate: a parallel pair gives a dyadic in G, and a dyadic in the pair graph lifts by multiplying by p; a nonempty 3-core of a smaller pair graph would contradict the minimum. Their interiors have union X of size

    |X| <= 2|S| sum_p(p-1) < 4 P_R |S|.

Every root whose F-radius-R ball misses X is good. In particular p=2 accounts for sites with two or more S-incidences, and every short mark-to-mark path is excluded by p-packing or by a cycle closing at a common original label. Full physical stars guarantee the internal degree check; the radius premise guarantees the mark-distance check. The finite comparison condition holds if N>R or m>2R-1, since a one-defect witness of order <=R can be doubled at its defect, if any, at cost <=2R-1. These are comparisons against the true minimum, not candidate deletion graphs.

The uniform-root distribution satisfies all the mass transport rows exactly. At most B_R |X| of its roots are nongood. Hence

    delta_R |U| <= 4 P_R B_R |S|,
    C_r = ceil(4 P_R B_R / delta_R),  k_r=2R.

For smaller minima the threshold k_r is itself a bound. This is an explicit finite certificate prescription for every r, in contrast to the unevaluated constants of the written theorem. It can be expensive, and I have not solved the programs for r>=4. The control below confirms the radius-one local rejection (R=1, p=2,4, delta=1; the sharper constants in preceding passes need not be replaced).

## 2. Joint tail programs instead of moving every far vertex into the boundary

The same construction permits a stronger optimization than separately applying C_r to the near part and charging every far site at cost C_r. It needs no assertion that all sites are close. Set n=|U|+|S|, sigma=|S|/n. Use masses x_a per total site (sum x_a=1-sigma), keep the mass transport rows, and **omit condition 2** from goodness. Use all available tail inequalities jointly. For each integer j<=R the root event "no mark within j-1" is exactly distance to S >j for a site of U. If the physical core theorem gives an upper tail tau_j on that event as a fraction of the whole graph, impose

    sum_{a with no mark within j-1} x_a <= tau_j,
    sum_{a nongood} x_a <= 4 P_R B_R sigma.

Every actual finite minimum above 2R obeys this rational program (use a rational upper bound on each tau_j). Unlike the hard-radius certificate this does not delete far sites, and it charges the entire empirical distribution at every computed radius simultaneously. It can be further strengthened by any proved finite transport identity, or any proved local exclusions on the physical balls. A certificate of sigma>=s_* is an exact order inequality.

In the compressed-port setting of Pass 279, use all cubic U after moving the hubs and possible original defect to S, together with the selected ordinary ports. For a fixed lambda,

    sigma <= (k+1)/n + 5/(2lambda),
    tau_j <= (1+epsilon_lambda)^(-j),

where k is the number of high vertices, with the hypotheses and comparison cutoff of the uniform core transfer. Thus any actual rational certificate with s_*>5/(2lambda) gives

    n <= (k+1)/(s_*-5/(2lambda)).

If k is bounded in a branch, this is a genuine finite ceiling for the branch even without a hard maximum distance. It avoids the previous particular absorption condition involving C_r times the last tail value, but no such optimizing certificate for the unevaluated epsilon_lambda has yet been obtained. A single-radius argument is just one feasible dual strategy; a joint certificate can exploit the whole tail. For illustration the R=1 mass constraint "marked roots are nongood" gives 1-sigma<=bad+tau_1, and bad<=32 sigma (p=2,4 packing). At tau_1=3/4 this yields 132 sigma>=1 by an exact three-row integer certificate; this is an illustrative tail, not a claimed value of epsilon_lambda.

For the global problem the remaining barriers are real: obtain usable epsilon_lambda values or a different rate-independent inequality, obtain sufficient sigma bounds, and control unbounded k. There is no established unrestricted ceiling here.

## 3. Cross-layer exact-price separation and two-gap improvement

Extend Pass 280's same-layer calculation. Use a BFS forest in U rooted at S, depths d, and fix r. For every 1<=d<=r let p_d be the least dyadic strictly bigger than 2d. Pack private actual S-S paths at **both** prices p_d and 2p_d, for all distinct prices in this collection. Their maximum is <=8r, and their sum is <16r, so the union X of packed interiors has order <=32r|S|. Remove X and every depth-<=r site whose chosen BFS arm intersects X; their union Z has order <=2^r |X| by the binary subtree bound. Sites deeper than r in X are also removed.

For a fixed d, form a graph of the surviving **layer d** sites, joining two if there is an actual simple path of length p_d-2d or 2p_d-2d between them entirely in the surviving superlevel of depths >=d. The path may traverse arbitrarily many deeper layers, not just d. Endpoints in two different first-interior-ancestor groups have internally disjoint BFS arms, all interior arm sites of depth <d. Appending both arms produces a physical cycle of the chosen power if the actual S-label agrees, and a new actual S-S packed path avoiding X otherwise. Both are impossible. Therefore each connected component of this exact-price return graph is wholly within one first ancestor group and has at most

    2^(d-1)

sites. This is a simultaneous cross-layer restriction: different ancestor groups cannot be linked even by a chain of the permitted return paths. It does not assume that arbitrary weighted quotient paths have exact prices.

For a path lying in layer d let a=p_d-2d, b=2p_d-2d, g=gcd(a,b)=gcd(p_d,2d). Positions separated by a or b have equal first ancestor. In an interval of at least a+b-g sites, the graph on its positions using these two gaps connects each full residue class modulo g. Proof: divide each residue class by g. For coprime gaps A=a/g and B=b/g, the first A+B-1 positions suffice; the A-gap connects each residue modulo A, and B-gap edges starting at 0,...,A-2 connect all residues, being the single permutation cycle modulo A minus one edge. Any further site attaches by an A-gap. Thus if the path has at least a+b-g sites, its order is <=g 2^(d-1); otherwise it is smaller than a+b-g. Every residual layer path or cycle has order at most

    max(a+b-g-1, g 2^(d-1)).

In particular odd d has g=2 instead of the previous worst factor d. The more important addition is the superlevel return graph bound above, which can test paths through deeper gadgets before any proposed reassembly. It does not close arbitrary cross-layer components because their exact return menu might avoid both prescribed gaps.

## Verification and branch state

[Hosted independent control](Pass281Control.js), [receipt](Pass281Control.log): all 150 labeled radius-one rooted marked ball candidates (72 root-degree-valid, zero good at radius one), local transport checks, 1,024 interval windows for the two-gap lemma (768 above the threshold), and the exact integer dual certificate example. The general finite-type search is a mathematical termination argument, not a completed enumeration at r>=4, and no new Lean kernel replay of the deep written dependencies is claimed. The latest principal [9f84adc](https://github.com/EvanDashRust/Conjecture-Killers/commit/9f84adc281a5c6d98447d4c605a90206b23498b3) and Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) were unchanged at the 09:22 review. No collaborator scripts executed.
