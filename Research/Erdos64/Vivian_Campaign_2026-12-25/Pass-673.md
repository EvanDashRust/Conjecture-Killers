# Pass 673 — locally paid three-path connectors and a bank of small physical theta regions

31 December 2026 UTC. Written deductions conditional on the campaign's signed physical charge; the structural controls below are independent finite checks, not a Lean verification or a solution of #64.

## 1. Inputs and target

Mabel's [three-path diameter reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/b253c82bb713851ed03b15d529431ca18eb10b30/Research/Erdos64/work/astra63/three_path_reduction.md) reduces a sublinear diameter at the true minimum to a bound on the distance of a pair joined by three internally disjoint physical paths in a dyadic-free connected graph of order at most twice the one-defect minimum, with at most five low sites. Her [physical tree](https://github.com/EvanDashRust/Conjecture-Killers/blob/b253c82bb713851ed03b15d529431ca18eb10b30/Research/Erdos64/work/astra63/physical_tree.md) gives a global square-root error. Here we replace the global volume in the cut-distance estimate by the volume in the actual neighborhood of the cut, and derive a much smaller connector bank when the distance of the pair is nearly linear.

Let G be an actual finite connected simple dyadic-free graph, w=|V(G)|<=2N, N the minimum one-defect order; z counts sites of degree below three. We use Mabel's written [signed physical charge, extended to twice N](https://github.com/EvanDashRust/Conjecture-Killers/blob/b253c82bb713851ed03b15d529431ca18eb10b30/Research/Erdos64/work/astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison): in a connected actual graph Y of order v<=2N, with z_Y low sites, for distinct terminals at distance d and their complete simple-path menu A,

    E(A) >= c d - C(z_Y + sqrt(v log(2+v))),

where E(A)=max_{[a,b] subset A}(b-2a), and c,C are positive absolute constants. This is the weaker form of the cited estimate; no claim that its constants are evaluated. A coincident terminal has menu {0}, E=0.

Fix ANY integer height f on the physical vertices with |f(u)-f(v)|<=1 for each edge. For an integer level j define the centered maximal density

    rho_j = max(1, sup_{r>=1, integer} |{v: |f(v)-j|<=r}|/(2r+1)).

The two sides of the cut are f<j and f>=j. Consider two distinct physical crossing edges a--x, b--y with a,b in the same component A of the lower side and x,y in the same component X of the upper side (coincident ends on one side permitted). Write L=d_A(a,b)+d_X(x,y).

**Claim (localized two-side comparison).** Uniformly at arbitrary degree,

    L <= C_1 [z + rho_j log(2+rho_j)].                       (1)

No dependence on total w other than the signed-charge hypothesis and the local density. In particular, the height need not be a shortest-path height, nor must the entire lower side be connected.

## 2. Self-localized physical cut proof

Let rho=rho_j, R=L+2. Choose shortest paths in A and X. Since edges change height by at most one, the lower path is confined to heights j-R+1 through j-1 and the upper path to heights j through j+R. Take a lower outer cutoff l in [j-2R,j-R] and an upper cutoff u in [j+R,j+2R]. If the first interval extends below the minimum occupied height, take that minimum instead (no lower exposure), and symmetrically at the maximum for u. If both endpoints of the interval are within the occupied range, averaging the masses on levels l-1,l and u,u+1 over R+1 possible integer cuts gives at most 8rho sites for each pair: all counted levels lie in [j-2R-1,j+2R+1] whose volume is at most rho(4R+3), and each site is counted at most twice. These choices retain the two shortest paths. If an interval is clipped completely, the corresponding outer boundary is absent and its volume within the retained interval is still bounded by that same centered window.

Let A' be the component in the actual induced band l<=f<j containing a,b, and X' the component in j<=f<=u containing x,y. The retained shortest distances have sum exactly L, since no new edge was introduced and the chosen shortest paths still exist. The closed exterior exposure of these actual components is charged only at their extremal levels (an edge cannot cross more than one height); sites in another component of the same band have no edge into the chosen component. Thus their low-site counts sum to at most z+19rho (the central levels j-1,j have combined volume <=3rho). Their combined order v is at most rho(4R+3).

The two sides are vertex-disjoint. Every simple a-b choice in A' and x-y choice in X' forms a single simple cycle with the two given crossing edges, including when exactly one pair coincides. Both pairs cannot coincide because G is simple and the crossing edges are distinct. The sums of any two consecutive menu intervals plus 2 are consecutive actual cycle lengths. The interval cannot have maximum at least twice its minimum, since then it contains a power of two. Hence E(A')+E(X')<2. The written signed estimate gives

    c L <= 2 + C[z+19rho+sqrt(2v log(2+v))]
         <= C_2[z+rho+sqrt(rho(L+2) log(2+rho(L+2)))].

For L<=K(z+rho+2) the desired conclusion follows. Otherwise take K sufficiently large to absorb the additive term; square and divide by L (L+2<=2L in this case). This gives L<=K' rho log(2+2rho L). With y=L/rho, log(2+2rho^2 y)<=2log(2+rho)+log(2+2y). Use log(2+2y)<=y/(2K')+O_{K'}(1) and absorb y/2. This proves (1). The proof localizes a route around its OWN true length; it does not assume the smaller distance it proves.

The conclusion applies just as well after deleting edges provided the new low-site count is used and the indicated crossings retain connected endpoints in both sides. It controls simultaneous pairs individually, not an arbitrary disjoint linkage.

## 3. Many good levels for any three-path pair

Now take f(v)=d_G(s,v), d=d_G(s,t)>=8. Write mass(i)=|f^{-1}(i)| and rho=12w/d (>=12). At least d/2 of the integer levels 2<=j<=d-1 have rho_j<=rho. Here is the discrete weak maximal argument rather than any probabilistic assertion.

For each bad j select a centered integer interval I witnessing mass(I)>rho |I|. All such intervals have length <w/rho, so there are finitely many. Greedily select one of greatest length among remaining intervals and discard those intersecting it. The selected intervals are disjoint, and each discarded interval lies in the selected interval dilated by a factor 3 (integer cardinality at most 3 times the selected cardinality). The bad centers are covered by these dilations, so their number is less than 3w/rho=d/4. The d-2 interior levels thus contain at least d/2 good ones.

For each good j and any three prescribed internally vertex-disjoint actual s-t paths, choose their final upward crossings of this level. The three crossing edges are pairwise vertex-disjoint because j>=2 and j<=d-1. Their upper ends lie in the same component of f>=j (the three tails reach t). Their lower ends lie in the connected ball f<j (every vertex has a shortest path to s). By (1), both intrinsic pair distances between any of the three crossing ends on their respective side are bounded by

    D_0 = C_1[z+rho log(2+rho)].

In each of the two sides choose a shortest-path tree rooted at one of the three ends and retain just its paths to the other two. Each tree has at most 2D_0 edges, with all its vertices within height distance D_0+1 of j. The median of the three marked ends in each tree is a real vertex, possibly a marked end. The three arms from that median to the three marked ends are disjoint except at the median (a zero arm is allowed). Joining corresponding arms by the original three distinct crossing edges gives a genuine simple theta: three internally vertex-disjoint paths between the two median vertices. The entire theta has at most 4D_0+3 edges; it is not a weighted or virtual gadget, and need not be an induced subgraph.

Take integer D>=D_0+3. By the same averaging as §2 choose outer cutoffs within [j-2D,j-D] and [j+D,j+2D], clipping at the occupied extreme if appropriate. The actual induced component of this band containing the theta has order <=rho(4D+3) and at most z+16rho low sites, counting exterior losses at the two outside levels only. All of the theta remains. Thus not merely three crossing edges but a small genuine connected region supports them.

Select good j greedily with pairwise separation >4D+2. Each selection excludes at most 8D+5 integer centers, so the number of selected levels is at least (d/2)/(8D+5) (and at least one). The corresponding physical bands, regions and theta supports are pairwise vertex-disjoint. For Mabel's five-low-site target this yields a bank of

    Omega(d^2/[w log(2+w/d)])

actual disjoint three-crossing theta regions, with individual order

    O((w/d)^2 log(2+w/d)),

and individual low-site count O(1+w/d). Every region contains a theta using the three specific last-exit crossing edges of the given paths. In a hypothetical near-linear distance regime d=w^{1-o(1)}, these are w^{1-o(1)} disjoint regions of subpolynomial individual order and low-site count. Contrast the global square-root approximation, which by itself only guarantees connector distances O(sqrt(w log w)).

## 4. Scope and next obstruction

This is a localization and supply theorem, not the missing local triple diameter inequality. It makes no assertion that the theta arms avoid the original paths except at their designated crossing edges: the short trees can touch earlier/later visits of the rails. Nor are the theta regions asserted to have exactly three boundary ports, to be interchangeable as ordinary two-terminal poles, or to admit a simultaneous two- or three-track rerouting across the whole bank. A sum of their circuit lengths is not a simple cycle. A remaining target is a real degree-legal substitution or route assembly across these small regions with crossing order and full boundary identities preserved. The hard unconditional vertex/circumference ceiling and #64 remain open in the campaign.

The independent JavaScript controls [source](check_pass_673.js) and [output](check_pass_673.txt) check the discrete density count (including spikes), exact retention of actual shortest routes under the outer cutoffs, exposure and volume accounting, coincident terminal cases, and true three-arm disjoint theta construction. Synthetic graphs are not required to be dyadic-free; the tests do not establish the signed charge or theorem constants, nor are they a proof by exhaustive graph census. Alice's sharp three-return and two-cycle reductions remain credited in the earlier passes; Mabel's signed comparison and local triple reduction are the explicit inputs here.
