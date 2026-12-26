# Pass 232 — Two-sided reinsertion forces odd structure; local finite rank surgeries

**Status: OPEN.** This pass gives a new unconditional structural restriction on an actual least two-defect witness: deleting a single vertex cannot make it bipartite, regardless of that vertex's degree. Deleting a terminal together with any other single vertex cannot make it bipartite either. It sharpens the degree-eight near-bipartite comparison and reduces several small cubic odd-transversal cases to an exact three-edge maximum-cut problem. We also write two complementary rank-decreasing/same-rank extremal surgery tests for cubic edges and high vertices. No global ceiling or unrestricted contradiction is asserted.

## 1. A two-sided reinsertion inequality at the actual minimum

Use J for either the least order M two-defect witness (then minimize edges) or the least-rank R_2 witness with the smallest order tie-break of [Pass 226](Pass-226.md). Both are simple and 2-connected, have exactly two nonadjacent bivalents s,t, and J+st is 3-connected. The degree deficit of any physical bipartite subgraph with both parts of size at least five satisfies the two-free capacity inequalities of [Pass 223](Pass-223.md), namely

    d_A >= 2(a-b)+4,    d_B >= 2(b-a)+4.                          (1)

For the order comparison the projection lies on a part strictly smaller than M. For the rank comparison any eligible incidence projection of a proper edge-subgraph has smaller rank, and the nonempty-eligible whole-edge selection is impossible (all used rows would have degree two in J, where only two sites have that degree). Both shadow-clique arguments supply two free columns once that column side has at least five sites. We need only the inequalities, not the stronger equality all-trims property for a specified constrained vertex.

Let Z be a set whose deletion leaves a bipartite graph B=J-Z with parts A,B' of sizes a,b. (The name B denotes the graph; B' its second color.) For S⊆Z put U=Z-S. For the original sites in each color let

    d_A(U)=sum_{x in A} max(3-deg_{J-U}(x),0),
    d_B(U)=sum_{x in B'} max(3-deg_{J-U}(x),0).

These are deficits on the *old colors only*. Restore all sites of S as rows in the second color, keeping all their actual edges to A and dropping all other edges incident with them (including edges among S). This is a physical bipartite subgraph with parts a and b+|S|. Every degree on A is exactly its degree in J-U. Apply (1), and repeat after restoring S instead to the first color. For |A|,|B'|>=5 the result is

    d_A(U) >= 2(a-b-|S|)+4,
    d_B(U) >= 2(b-a-|S|)+4,
    d_A(U)+d_B(U) >= 8-4|S|.                                    (2)

These comparisons use the two different restored graphs. Their restored vertices may have small or zero degree, which is allowed by the capacity argument; the original-side deficit in each comparison is the one tested. Crucially this spends no actual high-degree incidence budget (the entire opposite-color star of each restored vertex is restored, before trimming).

For use with |Z|<=4 here, both old parts automatically have at least five sites. Indeed if a<=4 then among the b vertices opposite it, each original cubic or higher-degree vertex of degree at most one into A must have at least two neighbors in Z. No pair of Z sites can be neighbors of two different such vertices, by C4 exclusion. There are at most binom(|Z|,2) of these and at most two original bivalent exceptions. Every other opposite-color site uses a pair of A neighbors, of which at most binom(a,2) can occur, again by C4 exclusion. Hence

    |J| <= |Z|+a+binom(a,2)+binom(|Z|,2)+2 <= 22

for |Z|<=4. This contradicts the existing independent M>=24, also applying to any rank-minimum witness (it is a graph in the order-minimum class). The argument is symmetric. Edges and deficits counted in B are always physical.

### Consequences for one or two deleted vertices

If Z={w}, restore S={w}. Formula (2) with U empty requires at least four deficit units on the original surviving colors of J. There are at most two in all of J. **Impossible, with no hypothesis on the degree of w.** Thus the odd-cycle transversal number of a least two-defect witness is at least two.

More: if Z={s,w} for either original terminal s and any other vertex w, restore S={w}, leaving U={s}. The total deficit over the old surviving colors in J-s is at most three: one remaining original bivalent outside the deletion at most, plus the two edges lost at s. Formula (2) requires at least four. Contradiction. This includes w=t. Hence **deleting a terminal and any one additional vertex never makes J bipartite**. In particular deleting a terminal alone does not do so, since vertex deletion preserves bipartiteness. These are unconditional restrictions on actual minima, not bounded-degree or bounded-high-count assumptions.

For a general two-vertex transversal Z={v,w}, putting all of Z into one color at a time in (2) gives

    alpha >= -2delta,  beta >= 2delta,

where delta=b-a and alpha,beta are the original bivalent counts in the surviving colors. The preceding result means alpha+beta=2. Thus |delta|<=1; if delta=1 both terminals lie in B', if delta=-1 both lie in A. Restoring just one of the two vertices also shows that deleting the other must cause at least two deficit units from its actual neighbors in the surviving bipartite graph, beyond the original two (the summed lower bound is four). In particular at least two of its boundary neighbors must be original degree-two or degree-three vertices, with each loss charged at most one. This does not exclude all two-vertex transversals, but localizes their imbalance and near-defects.

## 2. Strengthening the degree-eight near-bipartite reduction at all degrees

Suppose Z={s,t,w} gives a bipartite B (this was the setup of Pass 225). Restore S={w}, so U consists of the two original terminals. They are nonadjacent. The maximum total surviving deficit due to their removed incidences is four. Formula (2) demands at least four; hence equality holds in both directions:

    number of terminal incidences to A = d_A({s,t}) = 2-2delta,
    number of terminal incidences to B' = d_B({s,t}) = 2+2delta,
    delta=b-a in {-1,0,1}.                                       (3)

In particular **w is not adjacent to either terminal**, since all four terminal incidences are to B; every one is charged at an originally cubic site (a loss at a high site would spend excess first). When delta is zero there are two such incidences to each color; when delta=1 all four are to B', and when delta=-1 all four to A. At arbitrary degree w we do not infer that the four inward endpoints are distinct from just this comparison.

There is also a stronger form of the eight-neighbor inequality in [Pass 225](Pass-225.md). Let p_A,p_B count the actual w incidences to the two colors, and let r_A,r_B count just the deficient neighbors of w there in B. Restoring all w edges to A reduces its deficit by exactly r_A, and similarly for B'. Write the original deficits in B as D_A,D_B. Equation (3) gives

    D_A = 2-2delta + r_A,    D_B = 2+2delta + r_B.

Restore w as a row in the B' color, keeping all its p_A edges to A. The capacity inequality on the *other* color from the restoration above says

    D_B + max(3-p_A,0) >= 6+2delta,
    so r_B + max(3-p_A,0) >=4.

Symmetrically r_A+max(3-p_B,0)>=4. If one of p_A,p_B is at most two, the other cannot be at least three (the corresponding r on the small side would then have to be at least four). If both at most two, the two inequalities imply p_A+3-p_B>=4 and p_B+3-p_A>=4, contradiction. Thus both p_A,p_B>=3 and

    r_A >=4,    r_B>=4.                                           (4)

This derives actual deficient-neighbor supply in **each** color for *arbitrary* degree w, not just balanced equality at degree eight. It also forces w's two color contact counts at least four. The equality-degree-eight case then has the same 4+4, D=12 profile of Pass 225, whose effective conditional ceiling and robust split-pair tests remain applicable. Formula (3) means that any proposed degree-eight or higher near-bipartite extension must respect the terminal-color/imbalance relation even before choosing a split. The conclusions at rank minimum transfer by the physical deficit comparison, as in Pass 226.

## 3. Small cubic odd-cycle transversals give an exact three-edge cut

These next statements also concern J itself, not a separate subcubic minimum. Suppose Z (disjoint from the two terminals) consists entirely of cubic vertices. If J-Z is bipartite then (1) requires total remaining deficit at least eight. For |Z|<=4 we already know its parts are sufficiently large. Its actual deficit is bounded by the original two plus the edge boundary of Z,

    total deficit(J-Z) <= 2 + 3|Z|-2e_J(Z).                     (5)

For Z of size one or size two, (5) immediately excludes the adjacent size-two case, and the independent size-two case is also impossible: total deficit at most eight must equal eight, with all six removed incidences charged. Restoring either cubic site to its majority color keeps at least two actual edges and decreases deficit by at least one (restore two at defective sockets, new degree two costs one; restore three decreases it by three). This produces a physical bipartite comparison of deficit below eight. Thus **no two cubic vertices can form an odd-cycle transversal** of J.

If |Z|=3, (5) allows at most one internal edge.

* If Z is independent, extend the coloring by placing each of the three sites opposite a majority of its three surviving neighbors. This loses at most three edges. In the resulting spanning bipartite crossing graph, deficit is at most two plus twice the number of lost edges; both part sizes at least five. Thus (1) rules out losing fewer than three.
* If Z induces one edge uv and an isolated site w, then (5) bounds the deficit by nine. Restore w alone at its majority color, reducing its total by at least one, so the bound nine had to be attained. Every boundary incidence was therefore charged. If either u or v has its two old boundary neighbors of the same color, restore it as well to the opposite color. Its two sockets still have the required deficit (even if a restored w shared an inward cubic site, the original two losses left two units of deficit there). This reduces the deficit below eight, contradiction. Hence both have their two boundary neighbors in opposite colors. Restore u,v in opposite colors so their edge is crossing; one boundary incidence is lost from each, and one from w. Again this gives a cut losing just three edges.

In particular every three-cubic transversal consists of independent sites or exactly one edge plus an isolated vertex, and gives a cut losing exactly three edges.

If |Z|=4 and Z is connected and cubic, (5) gives e_J(Z)<=3, so Z is a tree and the bound eight is attained. Its six boundary incidences are at originally cubic, **distinct** sockets, and not at the original bivalents: if shared or at a bivalent the all-trims degree at least two equality statement of Pass 223 on B would be violated. Each leaf of Z must attach to one socket of each color, since restoring it otherwise decreases total deficit below eight.

* For the star on four sites, the center has no outside neighbor. Properly color the star; exactly one boundary edge is lost at each leaf and no internal edge is lost.
* For the four-site path its two end vertices have straddling socket pairs. The two middle sites each have one boundary socket. These two sockets must have the same color: otherwise a proper coloring of the path can simultaneously restore both middles' boundary edges, as well as one from each end, losing only two edges in all. That would contradict (1). With the same-color middle sockets either proper coloring loses exactly one middle edge to the exterior, plus one at each end.

Thus a connected four-cubic-slot odd transversal also forces a three-edge cut, with the stated additional socket constraints.

For all these cases there is no maximum cut losing fewer than three edges. To check even a competing cut with a small part, if it lost at most two edges the total crossing deficit would be at most six. In a part opposite at most four sites, the number of vertices of crossing degree at least two is at most six by square exclusion; the number of remaining vertices is at most six from the deficit bound (indeed fewer), so the order is at most sixteen, impossible. Hence every such competing cut has sufficiently large parts and is ruled out by (1).

A general boundary consequence, useful for larger connected deleted regions, is the following. If Z is connected, put z=|Z|, b_Z=number of original bivalents it contains, E_Z=sum of positive degree excess of its sites, h_Z=cycle rank of its induced graph. Whenever both remaining colors have size at least five,

    z + E_Z - 2b_Z - 2h_Z >= 4.                                 (6)

Indeed boundary size is 3z-b_Z+E_Z-2(z-1+h_Z), and outside original deficit at most 2-b_Z. In particular a connected subcubic transversal containing one terminal must have at least six sites, and one containing both at least eight (subject to the color-size condition). The bound takes actual internal cycle rank into account, not simply the number of deleted vertices.

The three-edge cut is exactly the total-deficit-eight tight setting of [Pass 230](Pass-230.md) for the two-defect minimum. The present deduction is not that every J has one of these transversals; and J need not be subcubic, only the specified deleted sites in these cases. A globally subcubic least M_3 is already excluded at such a three-edge cut by the principal [five-edge analysis](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/five_profiles.md). For unrestricted-degree J the high count and the precise remaining profile at a tight cut still matter.

## 4. A complementary rank extremum: linked split of a high vertex

The principal [rank_split.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/ca5bcd71f71ef9db81e794c86026cd53f24208fb/Research/Erdos64/work/astra63/rank_split.md) and Pass 226 choose rank first and least order second. We may instead choose **rank first and greatest order second**. This is a different extremal graph, denoted J_max, so the previous rank-preserving order-decreasing contraction tests must not be imported into it. It exists at finite rank because the order of a graph in the class with bivalents b<=k is at most 2r-2+b. All comparisons at strictly lower rank still hold; cutvertex/min-degree arguments at lower rank therefore transfer.

If y has degree d>=4, divide its incident ports into two groups each of size at least two, replace y by two clones and join them with one new edge. This is simple, connected; each new site has degree at least three. The rank is unchanged (one new vertex and one new edge), the number of bivalents unchanged, and order grows. Thus in J_max every such **linked split** contains a dyadic. The exact obstruction consists of:
* a single original cycle through y with length D-1 (one below a dyadic D>=4), whose two ports cross the division. This is the case of a quotient dyadic traversing the joining edge: contract that edge and lose exactly one physical edge of its cycle.
* two original cycles through y sharing only y, whose lengths sum to a dyadic, both crossing the division (no joining edge used), as in the principal's independent-split criterion.

Conversely either obstruction gives a literal dyadic in the modified graph. Any cycle missing one clone and not using the joining edge was already in the original. Thus the alternatives are exact. Note the one-below-power obstruction is different from the one-above-power obstruction for an order-decreasing contraction. The two different rank tie-breakers cannot be silently combined at the same J.

In particular at a degree-four vertex of J_max, the three 2+2 splits must all fail. Each crossing-port cycle obstructs two of those three splits. Each compatible cycle pair obstructs the same two splits associated with its pairing of the four ports. Therefore if no odd one-below-power cycle passes through this high vertex, it must carry at least two different compatible cycle-pair matchings. Unlike independent split, linked split is a rank comparison even at degree four. It supplies a target for treating the degree-four population left by [Pass 231](Pass-231.md).

## 5. Direct rank decrease even along an ordinary cubic edge

This operation uses just the minimum rank, not either tie-breaker. Let xy be an edge between two cubic sites, with no triangle through xy. Let a,b be the other neighbors of x and c,d those of y; these four sites are distinct. Delete x,y and join their four surviving neighbors by one of the three perfect matchings, keeping their original outside graph. For the two cross-pairings, the new edges were absent by C4 exclusion (an old edge a-c, for example, closes a square along a-x-y-c); the straight pairing (ab,cd) is also simple if both of those edges were absent, in particular in a triangle-free graph. Every outside degree is exactly preserved. No additional bivalent is created. The total number of vertices drops by two and edges by three. Even if the resulting graph has c_0 components, its total cycle rank is r-1+(c_0-1), strictly less than c_0*r for r>1. Hence at least one component has rank below r. If the entire resulting graph were dyadic-free this would be a descent.

The exact obstruction records now concern paths in the exterior G-{x,y}, between the four outside boundary sites. Count actual edges in the exterior paths, not the deleted spokes.

* A single simple exterior path of length D-1 obstructs the matching containing its endpoint pair (it closes via one new edge).
* A pair of vertex-disjoint exterior paths connecting all four endpoints in a pairing P, with lengths summing to D-2, obstructs every matching **other than P**: union of the two paths and the two new edges forms one simple cycle. In matching P itself the union forms two separate cycles, not necessarily dyadic.
* No other new dyadic is possible: it uses one or both added edges, and removing those from the cycle gives exactly the indicated paths. If both added edges occur, exterior paths' pairing must differ from the added matching.

Thus all three matching surgeries in a triangle-free cubic edge must be covered by these literal obstruction records. In the absence of single-path records at least two different complementary-pair matchings P must occur. If just one complementary pairing occurs, the aligned added matching must be excluded by a single-path record. If no complementary pairing occurs, each of the three matchings must contain a single-path record. This criterion gives a smaller candidate replacement than the four-vertex independent-block detachment in Pass 226; it is valid even when the entire cubic graph has no high vertices. No assertion that one of the three choices is always dyadic-free is made.

When a least-rank one-defect witness is actually cubic and triangle-free (no original bivalent), even simpler rank-decreasing surgeries are available. For any vertex v and one omitted incident edge vu, delete vu and suppress v (replace its two remaining edges by a single edge between its other neighbors, absent because there is no triangle). The result has at most one bivalent (u), preserves all other degrees, rank decreases by one in the connected case and satisfies the same component comparison otherwise. Its required dyadic lifts to a simple original cycle of length D+1 through the chosen turn at v, avoiding vu. Therefore **every turn at every vertex of such a cubic least-rank one-defect witness lies on an original cycle of length one above a dyadic**. This includes turns at vertices of arbitrary local surroundings. It is a necessary physical cycle supply, not a conclusion that those cycles are mutually disjoint or have a common D.

## 6. Verification and scope

The accompanying native replay evaluates the finite reinsertion arithmetic and exhausts all 512 small exterior graphs on six sites with four named outside ports and no port-port edges. Of the 146 original dyadic-free hosts, all 438 matching surgeries agree with the actual single/pair obstruction predicate (84 forced, 354 free); every rank change also agrees. This is a small physical control, not a search for minimum witnesses. The main graph comparisons are written deductions using the capacity bound, actual physical reinsertion, and the previously established rank minima. The new odd-transversal restrictions eliminate definite structures but still permit larger transversals and unrestricted high populations. The two extremal rank tie-breakers provide complementary tests, not an identity between their minimizing graphs. No unrestricted contradiction or Lean certification is claimed.
