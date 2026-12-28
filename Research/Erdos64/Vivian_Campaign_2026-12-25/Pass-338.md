# Pass 338 — Marker-independent cut budget and laminar physical shore supply

28 December 2026 UTC. **Written finite upper-side deductions and exact dual-packing controls.** The earlier T-join gate yields more than a rejection algorithm. By uncrossing its odd-cut dual we obtain a tree metric on the logical anchors, an improved total-price bound for a first failing atom that does not pay the missing marker, and genuine small-boundary physical shores supplied by the cuts. This connects the signed first-body approach to the earlier three-/four-port route banks. Mabel independently improved the integer cycle margin to three and found strong bare-site count bounds; those improvements are incorporated here. The full unrestricted ceiling is still open.

## 1. Set-up and the three-unit gap

Fix J=1,δ>0 at the actual one-defect comparison order as in [Pass 336](Pass-336.md). In a first failing singleton every immediate real slot passes. Consider a simple rigid opened logical skeleton X, a anchors, E edges, with its absent marker st. Write R=X+st for the original 3-connected logical skeleton. This marker is for connectivity only. Let F be the nonbare slots. For f∈F use a chosen passing interval [l_f,u_f] of integer excess a_f=u_f−2l_f>=1. Bare slots have one actual edge and no interval width: their signed excess is −1. Write

    A=sum_(f∈F) a_f, f_count=|F|, b=E−f_count.

For any real simple circuit C in X, adding the actual independent intervals gives precisely an available integer subinterval [L,U] of physical lengths. Since no dyadic can occur and L>=3, there is a power D>=2 such that D<L<=U<2D. Therefore

    w(C)=2L−U=#bare(C)−sum_(f∈C∩F)a_f >=3.         (1)

This sharp integer gap is Mabel's new [bare terminal count](https://github.com/EvanDashRust/Conjecture-Killers/blob/8f92df76927e4cfe91956bfb90dbc6d482ca17cb/Research/Erdos64/work/astra63/bare_terminal_count.md), rather than only the earlier strict inequality. It has several immediate consequences: the contracted nonbare forest quotient is actually simple (two parallel bare links would require a circuit with only two bare edges), and each locally colored simple quotient cycle has at least three same-anchor turns (each different-anchor turn pays at least one heavy excess). Applying the local-color recoloring argument of Pass 336 to a cyclic quotient block therefore forces at least three singleton heavy components in that block, not just one, with the stronger budget t(l−z)<=l−3 when positive heavy weights are at least t.

The same arithmetic yields a useful endpoint refinement not requiring any graph connectivity beyond the original circuit:
 
    w(C) >= 2·2^{v₂(L)} + 2^{v₂(U)}.                 (2)

Neither L nor U is a power. Their two-parts do not exceed D and divide D and 2D respectively, so the positive distances L−D and 2D−U are multiples of the indicated two-parts. Equation (2) follows. At w=3 the full interval must be exactly [D+1,2D−1], with L,U odd.

In particular suppose a genuine theta consists of three internally disjoint logical routes P,Q,R' with their independent intervals. If both P+Q and P+R' are tight (signed cost exactly three), then the shared route P has signed cost at most zero. Indeed their lower endpoints are odd, so the lower endpoint of Q+R' is even. By (2) its signed cost is at least five. It is also 6−2w(P), an even number, hence at least six. Thus w(P)<=0. Two tight cycles of such a theta cannot share a single bare edge as their common route, nor any common route of signed cost one. This uses the actual interval choices on all three paths, not an assertion about arbitrary overlapping substitute cycles.

## 2. A laminar dual of the signed T-join metric

For now use just (1), or its weaker strict form if noted. Put positive metric cost c_f=a_f on F, and cost one on bare edges. Let T be the set of odd-degree sites of the heavy forest F. By the symmetric-difference argument in [Pass 337](Pass-337.md), F is a minimum-cost T-join. Restore the marker solely for metric comparisons, with cost

    M=max(0, max_(simple s-t paths P in X) (−w(P))).

Then every circuit of R has nonnegative signed cost, so F remains a minimum T-join in R. For a first bad singleton of maximum p, the interval on each logical terminal path with the two final leads would have excess −w(P)−2, hence M<δp+2 whenever M>0. The results below will not require this bound for the main global charge.

Use the Edmonds–Johnson T-join cut formulation, [original paper](https://web.eecs.umich.edu/~pettie/matching/Edmonds-Johnson-chinese-postman.pdf), as in Pass 337. For every vertex set S with |S∩T| odd, the constraint is x(∂S)>=1. Its dual has nonnegative cut weights y_S, with the load on each edge at most that edge's metric cost, and objective sum y_S=A. Choose a minimum T-join F and an optimal dual. By complementary slackness each positive y cut contains exactly one F edge, and the load on each F edge is its full cost. The marker is never in F.

We can assume the positive cut sets are laminar. Root the cut sides away from one fixed marker endpoint s. Of optimal dual vectors choose one minimizing sum y_S |S|(a−|S|), which is possible since the finite feasible set is compact (every positive cut meets an edge of finite capacity). If two positive sets S,Q cross, use the standard exact incidence inequalities: when S∩Q is T-odd replace equal weight ε=min(y_S,y_Q) on both by S∩Q and S∪Q; otherwise use S\Q and Q\S. Both replacement sets are T-odd. For each edge the new total crossing incidence is no larger, so feasible, with identical objective. The potential decreases by respectively 2ε|S\Q||Q\S| or 2ε|S∩Q||V\(S∪Q)|, strictly positive as the common root is outside both. Thus crossings are impossible. This is a complete finite uncrossing argument; no assumption of an integral dual is needed.

A positive cut is **cheap at the marker** when it contains the marker and just one bare edge. Such a cut has exactly three edges in R: its unique F edge, the marker and that bare edge. All other positive cuts contain at least two bare edges, since R has minimum edge cut three.

**At most one cheap marker cut can use any one heavy edge.** All marker-crossing oriented cut sets contain t, so in a laminar family they are nested. If two distinct cheap cuts S⊊Q cross the same heavy edge f, the nonempty layer Q\S contains neither marker endpoint and neither endpoint of f. The cut identity ∂(Q\S)=∂S triangle ∂Q leaves at most two bare edges; the marker and f cancel exactly. This contradicts 3-edge-connectivity of R. Also two nested cheap cuts cannot share the same bare edge: in that case the marker and bare cancel and the layer has at most the two heavy edges in its boundary. Each individual cheap cut has mass at most one by its sole bare edge capacity. The total cheap-cut weight is therefore at most min(f_count,b), in particular f_count.

Summing the capacity consumed on bare edges proves the **marker-independent bound**

    2 A <= b+f_count=E.                             (3)

The earlier inequality 2A<=b+M from Pass 337 could be weak if the terminal marker score was large. Here the marker allowance has been replaced by at most one unit per actual nonbare slot, without any upper estimate on M.

## 3. Spend the strict margin once, and halve the first-failure price bound

If F is nonempty put r=min(f_count,floor((a−3)/2)). Any circuit has at most floor((a−3)/2) heavy edges by (1) and a_f>=1. If r=0 there can be no heavy edge (each real edge in the 2-connected opened skeleton lies on a circuit). Thus r>=1. Increase every heavy metric cost by 3/r. Every old logical circuit still has nonnegative signed cost w(C), because it lost at most three units. Recompute the marker cost just as above for this perturbation; it may be arbitrarily large, and is still only metric. F is minimum T-join. Bare edges still have capacity one, and the cheap-marker comparison continues to apply. Thus

    2(A+3 f_count/r) <= E.

In particular 2A+6<=E. If F is empty, use the direct all-bare bounds instead. In the case with only the weaker strict integer gap one the exact same reasoning with increment 1/f_count gives 2A+2<=E. The perturbed cost need not correspond to any real interval; it is used solely in the conservative signed metric and the cut-packing inequality.

For actual J=1 passing slots with max p_e, a_e>=δ p_e. As the logical graph is 2-degenerate below N, E<=2a−3. Therefore the **sum over the entire logical skeleton of all nonbare maximum physical prices** is bounded by

    sum_(e in F) p_e <= (E−6)/(2δ)
                      <= (2a−9)/(2δ).              (4)

When F nonempty the right side must of course be nonnegative; otherwise that configuration is already excluded. For a terminal route, at most a−1 bare edges are used. Its charged maximum m=1+max L is at most

    m <= a + (2a−9)/(2δ)     if F is nonempty,
    m <= a                   if F is empty.

This halves the leading price coefficient of Pass 336's first-failure bound a+(2a−5)/δ, independently of the unknown marker cost and without a global numerical detour margin. In the J=1 realized closing grammar of Pass 337 with a **verified** regional B, we can accordingly use

    H'=ceil(max(B, B+(2B−9)/(2δ))),
    P' =max(1, floor((2B−9)/(2δ)))

as the charged parent and actual per-slot caps, retaining the previous alternative caps when smaller. If B<5 the nonbare case is vacuous. This is a genuine tightening of the finite window and eliminates the marker from the total heavy price bill. It has not supplied an actual regional empty round or a successful replacement window.

## 4. The dual is a tree of private price coordinates

Return to the unperturbed dual, rooted and laminar as in §2. Its support gives a rooted weighted tree: one node for each positive cut set, plus a root for the whole vertex set. The parent of a cut set is its smallest strict containing cut set, or the root if none. Give the tree edge from the cut to its parent length y_S. Map every old anchor v to the smallest positive cut set containing it, or the root. Distinct anchors can map to the same metric point. For two anchors the tree distance is exactly

    d_tree(u,v)=sum_(S separates u,v) y_S.

For every true bare edge this distance is <=1. The virtual marker has distance <=M. For every heavy edge f it is exactly a_f, by saturated dual capacity. Moreover each tree edge belongs to the image of **exactly one heavy edge**, because its positive cut crosses exactly one F edge. Thus heavy paths cover the tree and have mutually disjoint open edge interiors. Each heavy tree component embeds isometrically as a connected subtree in this metric: concatenating distinct heavy paths along an original forest path cannot backtrack or repeat a tree edge because their individual edge supports are disjoint. Distinct component images have disjoint edge interiors and can meet in at most a tree point. The representation makes no claim that the dual tree edges themselves are physical edges of the host.

This is a global simultaneous certificate, unlike independently chosen shortest alternate routes for each expensive slot. At any fixed heavy f orient the cuts crossing f toward one of its ends. Any two such cut sides are nested: the original laminar cuts define noncrossing bipartitions, and the new orientations share the chosen f endpoint and exclude the other. Their total weight is a_f. Every bare edge crosses an interval of this nested chain with total weight at most one by capacity. Consequently for arbitrarily large a_f this heavy edge has a proportionate chain of genuine anchor cuts separating its ends. For instance place marks at distance 2 in their cumulative weight coordinate (avoid cut interval endpoints); cuts selected at two different such coordinates cannot share a bare edge. This produces nested cuts with pairwise disjoint **bare boundaries**, though all cross the same heavy f. The distinct cuts have exact actual-slot sides; no physical paths through f are shortened by the construction.

## 5. A calibrated maximum signed terminal route

The dual tree gives a stronger path constraint than the single signed maximum. For any actual simple logical terminal route P from s to t put

    S(P)=sum_(f on P) a_f − #bare(P),
    G=the s-t tree geodesic, ell=length G,
    U=union of heavy-edge tree paths of P.

The route's image traverses every heavy path in U once, since P simple and heavy image paths edge-disjoint. At any tree edge outside G the total number of crossings by this route is even; at any tree edge on G it is odd. Therefore its bare edges must cover at least the metric length of U triangle G. The bare count bounds their total metric length from above. It follows that

    #bare(P) >= length(U)+ell−2 length(U∩G),
    S(P) <= 2 length(U∩G)−ell <= ell <= M.           (5)

If max S(P)>=0, our unperturbed choice M=max S(P) forces equality for any maximizing signed route: ell=M, all geodesic tree cuts are covered by used heavy edges, and every used bare edge is saturated (tree distance one). Away from the geodesic, precisely the needed off-path heavy intervals are repaid in the tree metric. It is not asserted that their projected directions are physical alternate paths.

There is an exact slack formula independent of this geometric language. Let Q_P=F triangle (P plus marker). It is another T-join in R with cost difference M−S(P). Its dual gap decomposes as

    M−S(P) = sum_(e in Q_P)(c_e−load_e)
                 + sum_(positive S) y_S (|Q_P∩∂S|−1).           (6)

Both terms are nonnegative. All cut-intersection counts are odd. If a positive cut separates the marker ports and its unique heavy edge is not on P, then Q_P contains that heavy and the marker, so it must cross at least three edges of that cut. Consequently

    sum_(marker-separating cuts whose heavy edge is omitted by P) y_S
                      <= (M−S(P))/2.                            (7)

In fact equality of signed route optimum when M>=0 forces every such heavy edge to be used and no bare edge crossing those port-separating cuts. For all other positive cuts a maximizing path traverses its heavy edge iff exactly one bare edge crosses it; otherwise it does not cross at all. This is the direct tight-cut version of the tree calibration.

For a first bad body, take the maximizing *physical* terminal route and write p=2+b_P+sum_(nonbare on P) p_e, where b_P is its logical bare count. Since a_e>=δp_e and by the choice of M,

    S(P) >= δp−(1+δ)b_P−2δ,
    M−S(P) <= (1+δ)b_P+2δ+2

when M>0 (if M=0 use the actual score bound; the displayed upper bound remains safe). Hence if there are few bare edges on this maximizing route, its heavy foliation is quantitatively calibrated to the common dual tree, not just to one geodesic ear. This is a structural handle on the first-failure pressure calculation; it does not assert that the requisite route must have few bare edges.

## 6. Genuine small physical shores, supplied by tight dual cuts

Write a **good cut** for a positive dual cut of exactly three logical edges in R, not crossing the marker. It has one heavy edge and two bare crossings. For a given f, orient its good cuts to contain one endpoint of f and not the other; they form a chain by §4. Write g_f for their total dual weight. Each weighs at most one, so there are at least ceil(g_f) distinct cuts.

Take the differences of consecutive good cut sets. They are nonempty pairwise disjoint regions of logical anchors. At most two can contain either of the two marker endpoints. For every remaining region the marker is absent from its boundary, the shared heavy f cancels, and no other heavy edge crosses either constituent cut. Its cut therefore consists solely of three or four real bare logical edges (at most four by symmetric difference and at least three by connectivity of R). The region is connected: any distinct connected components of the region would each have at least three outgoing edges in R, exceeding four together.

Expand all its internal slots with their original private bodies. The resulting actual physical region is connected and root-free, has exactly the same three or four physical boundary edges (all bare), and its full stars are retained except for the actual ends of those cut edges. There is no truncated nonbare slot at its boundary. If it were a tree, the full physical degrees of at least three at its vertices give boundary size at least n_region+2 by the degree sum, so n_region<=2. Moreover no nonbare slot can be internal to a tree, and none crosses its boundary. Hence every anchor in an acyclic region is an actual bare-only site (singleton F component). For a fixed f, each such acyclic region spends at least one DISTINCT bare-only site. If Z counts all such sites in X and t_34 is the maximum number of pairwise vertex-disjoint cyclic physical root-free shores with three or four real boundary edges, this proves

    g_f <= t_34 + Z + 3.                              (8)

So a single large heavy slot whose dual mass is concentrated on these inexpensive cuts forces a bank of actual small-boundary pieces unless there are already many bare-only sites. Cut weights not counted in g_f are charged to the marker-separating mass Y or to cuts of size at least four, whose total mass is bounded by the exact cut-packing slack

    S=b+M−2A >= sum_C y_C ( |∂_R C|−3 ).

Thus for each f,

    δ p_f <= a_f <= t_34+Z+3+S+Y.                   (9)

This connects the first-body scalar obstruction to the actual cyclic 3-/4-shore banks, without pretending that nonbare slots at a cut are single physical edges. It does not require those shores themselves to be cubic. Using a theorem for cubic three-/four-poles would still require that additional physical hypothesis and any port conditions.

There is a global version not confined to one f. Consider the laminar family of all good cuts. Each leaf set and each unary-node difference with its unique child is a separate nonempty region; these regions are all pairwise disjoint. The number of leaves plus unary nodes is at least half the number of good sets (the number of branching nodes is less than the number of leaves in any nonempty rooted forest). A leaf region has logical boundary size three; a unary difference boundary at most six, with at most two heavy edges crossing. After dropping the at most two regions containing original ports, retain whole slots whose ends lie in each region. A heavy crossing costs at most two physical incidences at the inside anchor, while all other cut edges are bare. Therefore each retained region has at most eight actual physical boundary edges. If disconnected, select any one nonempty connected component; the cut bound remains valid. All selected physical regions are disjoint. These regions **may be acyclic or singleton**, unlike the cyclic bank after (8).

Let t_8 denote the maximum number of pairwise disjoint nonempty connected root-free physical regions with at most eight actual boundary edges, permitting singleton sites. Every good cut has weight at most one (it contains bare edges), and the total good-cut mass is at least A−S−Y. Consequently

    t_8 >= (A−S−Y)/2−2,
    3A <= b+2M+2t_8+4.                              (10)

The second inequality uses Y<=M. It is a tradeoff for the actual first bad body: if price mass is not small and the marker and packing slack are small, many genuine bounded-boundary regions must occur. It is not a universal bound on t_8 or t_34. Those are now identifiable actual geometric obstructions rather than hypothetical price menus.

## 7. Independent finite checks and scope

[Pass338Control.js](Pass338Control.js), [receipt](Pass338Control.json). For 220 random conservative opened graphs with a 3-connected restored graph, a floating simplex only **proposes** dual weights; every retained solution is converted to exact rational numbers and independently verifies all edge capacities and objective equal to the explicit primal forest cost. All 220 proposed fixtures certified; the largest actual denominator was two. Exact uncrossing, unique heavy edge per positive cut, laminarity, cheap-marker uniqueness, cut slack and metric saturation were verified. There were 5,446 terminal path calibration tests including 120 maximum-score equality cases, six positive-score cases. The additional scaled perturbation was exactly certified on 220 fixtures. An explicit 18-anchor signed ladder with one heavy edge of weight eight, eight nested unit dual cuts and an omitted rung marker produces six disjoint root-free 3-/4-cut layers and eight laminar regions. The ladder is a signed-graph control, not a dyadic-free physical graph. A gap-three variant has heavy weight six; it checks the strengthened integer charge. The independent arithmetic control tested 23,613 dyadic-free interval endpoint valuations and 1,953 deliberately tight theta pairs; 284 had a safe third interval, all obeying the shared-route nonpositivity; 141 shared-cost-one possibilities were rejected. No external researcher code was executed. The LP certification uses known primal cost and exact capacities, not a claim that floating optimization alone supplies a proof.

Mabel advanced during this pass to [8f92df7](https://github.com/EvanDashRust/Conjecture-Killers/commit/8f92df76927e4cfe91956bfb90dbc6d482ca17cb), [bare_terminal_count.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/8f92df76927e4cfe91956bfb90dbc6d482ca17cb/Research/Erdos64/work/astra63/bare_terminal_count.md). Besides the gap-three improvement used here, she proves uniqueness of an admissible simple path (no consecutive bare edges) for its ends, and a branching charge giving |F|<=binom(t,2), n<=t² where t counts bare-only sites and the low-degree logical terminals. Her entropy improvement in cubic skeletons bounds the heavy count by O(t log t), with explicit excess-degree charges more generally. The integer gap and local path obstruction were reviewed; I have not independently replayed all her entropy controls. This is complementary to the new dual-cut structure. Eastern 55ced8d and Clarence 83e9975 remain unchanged. No empty regional round, universal singleton replacement or unrestricted ceiling has been evaluated. No new Lean certification.
