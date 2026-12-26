# Pass 223 — Finite two-defect ceilings without bipartiteness, and a five-column shadow obstruction

**Status:** Erdős #64 remains open. This pass responds to the [Operation Vise bridge audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/ViseHandoff.md). The new upper bounds use the actual finite two-defect minimum and do not require a sequence of growing minima, an optimal path packing, or a growing one-defect comparison budget. The constants in the cited bounded-degree theorems remain non-effective. A lower bound for an unrestricted least M is not an upper bound, and existence of M does not itself disprove #64.

Use M for the least order of a nonempty simple dyadic-free graph with minimum degree at least two and at most two bivalent vertices, or infinity. A dyadic is a cycle of length 4,8,16,... . Every counterexample to #64 would imply M finite. If M is finite, let J be its witness of fewest edges. The [finite separator proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/becce34c9485c3251fa008afb5a635cc0b16041d/Research/Erdos64/work/shore_push/UnrestrictedPoleCuts.md) gives exactly two nonadjacent bivalent vertices s,t and a simple 3-connected host J+st. The other J sites have degree at least three. In particular the extra comparison at M is available at every strictly smaller order, no matter how small the difference of orders. The principal's [FiniteHandoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/FiniteHandoff.md) reports M≥24; we do not need this lower bound for section 1.

## 1. A monochromatic assumption is unnecessary at the true two-defect minimum

Let Y be any subset of vertices of J with t=|Y| such that F=J-Y has maximum degree at most a fixed Delta≥3. The new conclusion is that there is a constant K_Delta, independent of the degrees at Y and independent of every graph parameter other than Delta, with

    M <= K_Delta (1+t).                                            (1)

This is a linear upper order bound for the least two-defect witness itself when its large-degree site count is bounded. Unlike [Pass 222](Pass-222.md) the hub set need not be monochromatic and J need not have a bipartite exterior.

### Marking the low-degree portion

Mark the surviving terminals s,t in F. In each component with cut vertices, mark one site in every open leaf block not already containing a mark. The open leaf block U excludes its unique cut vertex x, is connected, and includes singleton open bridge blocks. In a component without cut vertices mark enough sites to have two marks, or one for a singleton. Add up to three arbitrary F sites to ensure at least three marks when F has at least three vertices. If |F|<3 the theorem is immediate.

Every component of F has a mark. After deleting any one vertex, each nonempty remaining component still contains a surviving mark (for a cut vertex use the leaf blocks in the respective block-tree branches; for a noncut vertex use the presence of at least two marks, except when its deletion empties a singleton). Therefore every nonempty U'⊆F minus the marks has at least two outside neighbors in F. This need not hold before marking.

Count the new marks by considering the following disjoint-interior bodies: every open leaf block missing the surviving terminals; and every whole terminal-free component with no cut vertices. The joint of the first kind is x. The second has no joint. All interiors U have full original J degrees at least three, and every exit goes to Y or the joint. The boundary of U in J has size at least three: U misses both terminals and is unchanged by the added edge st, and removing its boundary from J+st would otherwise separate U from some surviving exterior site. More precisely for a leaf body we only need at least one Y label, and for a jointless component at least two distinct Y labels. These weaker properties follow already from 2-connectivity of J and the two terminals outside U. If U happened to have boundary exactly the two terminals in the jointless case it would have no joint and both terminals in Y, still giving two labels. If there is one boundary site, another outside terminal survives and 3-connectivity rules it out.

### Single-apex fold at finite M

Keep the body with its actual joint incidences, identifying all actual label ends Y to one fresh vertex r. If a repeated incidence is made, the corresponding original path of length two through one U site between two different labels is a power opening. Otherwise the auxiliary graph is simple. If it has a dyadic, the cycle must use r; split at that vertex to get a physical power path between two distinct Y sites, possibly through the joint. Equal physical labels would close an actual dyadic in J.

Before using the fold comparison, put aside bodies with |U|+2>=M, at most two disjoint open bodies when M>10. Any other fold has strictly fewer than M sites, even before pruning. If it is dyadic-free this gives a contradiction. The apex has degree at least one and the joint (if present) at least one. All U degrees are retained. The graph has a cycle: in the joint case the edge count exceeds the tree edge count by at least |U|/2, since there are |U|+2 sites and degree sum at least 3|U|+2. In the jointless case the same count uses at least two label incidences and |U|+1 sites. In particular pruning leaves leaves a nonempty minimum-degree-two core. At all stages there are at most two sites of degree below three, since deleting a leaf affects only its sole neighbor. The resulting graph has at most two bivalents. This contradicts finite M. No bipartiteness, parity double, or comparison at a growing one-defect minimum was needed.

### Charge the number of marks

Pick one power opening in each failed body. Distinct leaf bodies sharing a joint x are at most Delta, since their actual x-neighbors in F are distinct. Retain one per joint, retaining all jointless bodies with openings. Their interiors are then disjoint off Y: open leaf bodies are private, no joint lies inside another open leaf, and all selected joints are different.

For a fixed power D≥2, project the openings as edges on Y. They are simple because a parallel pair gives a 2D-cycle, and a logical dyadic cycle lifts to a physical dyadic using the private interiors. The projected graph is 2-degenerate at M whenever t<M, since any subgraph of minimum degree three would be a smaller witness. If t=M, (1) is trivial and not at issue. Thus there are at most 2t such edges. The disjoint interior count also gives at most M/(D-1). Summing the minimum of these bounds over D=2,4,8,... gives at most

    2t(log_2(2M/t)+1)

selected openings, read as zero when t=0. Split at 2M/t and bound the larger prices by a geometric series. Undo the bounded joint thinning and count at most two marks per whole body and one per open leaf. Including the terminals, existing terminal-bearing components, the large-body exceptions, and the three additional marks, slack gives

    |Z_F| <= 12 + 4Delta t(log_2(2M/t)+1).                           (2)

This is a finite count using the actual order M. The logarithm in M/t, not log M alone, will be absorbed.

### Apply the many-hub theorem without a growing-order comparison

Write B=N_J(Y)∩F. We already verified the two-neighbor condition for all nonempty U'⊆F-Z_F. If U' also misses B, its entire external boundary in J+st equals its boundary in F, since it misses the terminals and has no Y incidence. If that boundary has at most two members, deleting them from the 3-connected host J+st separates U' from a surviving site among the three added marks (or from Y). This is impossible. Thus the three-neighbor condition also holds away from B.

Apply the principal's [many-hub theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/many_hubs.md) to J,Y,F,Z_F. Its constant M_Delta depends only on Delta. In particular it is a theorem on all finite graphs satisfying its stated boundary and degree tests, independent of any least-order comparison. It gives

    M <= t + M_Delta(13+t+4Delta t(log_2(2M/t)+1)).                 (3)

With h=1+t and x=M/h≥1, t log_2(h/t)≤h, so t(log_2(2M/t)+1)≤h(log_2(2x)+2). Consequently x≤A+B' log_2(2x), with A=1+M_Delta(13+8Delta) and B'=4Delta M_Delta. Since log_2(2x)≤3√x for x≥1, x≤2A+9(B')². Taking K_Delta=max{10,2A+9(B')²} proves (1). The constants are not numerical because M_Delta is not effective.

**Consequences at finite M.** For Y the actual high sites (degree at least four), Delta=3, so M is at most K_3(1+|Y|), with no bipartite assumption. For Y the sites with degree exceeding any fixed k≥3, Delta=k, and

    |{v:d_J(v)>k}| >= M/K_k - 1.                                   (4)

This is a finite minimum-specific degree-tail constraint. In particular a minimum with a bounded number of high sites has a fixed conditional ceiling. It does not imply an unrestricted bound by letting k grow, since K_k depends on k. The bound is on actual number of high sites, not their total degree or neighborhood volume.

There is a genuine logical distinction from the earlier growing bare-linkage argument: the only minimality comparisons in this proof are at one fixed M, and the three-connectivity is a finite structural theorem about J+st. No unbounded series of M witnesses is introduced. A bounded-degree constant still enters as a previously proved theorem, not as a new asymptotic assumption about J.

## 2. An unrestricted N/M bridge inequality with arbitrary hubs

There is a useful companion version in the least-one-defect setting, also without assuming a bipartite exterior, if the two-defect minimum M is large enough.

Let H be a least one-defect witness of order N, let Z0 be nonempty containing its possible bivalent vertex, X=H-Z0, P=N_H(Z0)∩X. Take any hub set Y⊆X, size t, with F=X-Y of max degree Delta. Write h=1+|Z0|+|P|+t. Let C_Delta be the ordinary linear-loss constant and M_Delta the many-hub constant.

Use the leaf marks of Pass 222, with P∩F as initial marks. Fold labels of any color to one apex in the same way as section 1. This time a successful one-joint fold only yields a graph with at most two defects, not necessarily one. But its order before pruning is at most |U|+2, so success requires |U|>=M-2. The number of such disjoint open bodies is at most N/(M-2). Successful no-joint bodies yield one-defect graphs below N and are impossible. Failed bodies are again counted by the power projection, summing min(2t,N/(D-1)) (the projections have fewer than N vertices). Allowing slack, the mark cost is at most

    2|P| + 4 + 4Delta t(log_2(2N/t)+1) + 2N/(M-2).

The two-neighbor condition on F minus the marks follows from the same block-tree argument.

For the three-neighbor condition off Y, suppose a nonempty unmarked component has at most two F-neighbors and no Y-neighbor. As in Pass 222 choose a smallest such component avoiding P, cap its actual two boundary sites, obtaining a 3-connected host, and apply linear loss to its full interior U. Then |U|<=C_Delta(1+2Delta). The original U plus its two contacts has at most two defects after pruning any leaves; it is dyadic-free, so

    M <= C_Delta(1+2Delta)+2.

There is no parity/doubling step: the comparison is now at the two-defect minimum M. Thus if M exceeds this fixed threshold the three-neighbor condition holds. Apply the many-hub theorem and absorb the successful-body term if M>=4M_Delta+2. The result is

    either M <= max{C_Delta(1+2Delta)+2,4M_Delta+2},
    or N <= K'_Delta (1+|Z0|+|P|+t).                               (5)

Here K'_Delta is another constant obtained by the same logarithm absorption (with a factor two from moving the N term to the left). These are rigorous conditional order inequalities, not an argument that a finite N would give unbounded M. In particular when M is small we have not excluded it and cannot conclude that N is small; when M is large the previous bipartite-exterior ceiling extends without a color restriction under the indicated bounded residual degree. This is one finite formulation of the missing bridge. Its limitation is that the threshold involving C_Delta and M_Delta is nonnumerical, and the number of large-degree sites in an arbitrary least graph has not been bounded.

## 3. A four-column maximum clique in a cubic-row shadow

A separate finite observation improves the capacity estimates used in the principal's [incidence_packing.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/b6ec49b6336430c2d1cedfce86cebeee35c36ac2/Research/Erdos64/work/astra63/incidence_packing.md). In a bipartite dyadic-free graph trim every row to degree at most three. In the shadow on the columns join a pair when it has a common retained row. Then

    the shadow has clique number at most four.                    (6)

Proof. A pair of columns belongs to at most one row, since otherwise there is a square. Suppose five columns form a clique. Every 4-subset of these five must have a row incident to three of its columns. Otherwise for any cyclic ordering of those four columns, the four consecutive pairs have four different physical witness rows: two pairs sharing a row would either be disjoint (row degree at most three) or give a three-column row. Their alternating physical cycle would have length eight. 

Each row containing exactly three of the five columns can cover just two of the five 4-subsets. Thus at least three distinct three-column rows are necessary. But their triples intersect pairwise in at most one point, by square exclusion. Three triples with this property have union of size at least 9-3=6, impossible on five columns. This proves (6). It is tight as a shadow statement: four columns, one row joining three and three further rows joining the remaining column to each of those three give a square- and eight-cycle-free physical graph. 

In particular one can always free a pair of columns with no common retained row as soon as there are five columns, or free such a pair avoiding a specified constrained column when there are six. No inequality involving the numbers of rows or column-pair counts is needed. This applies to each fresh trim, even when the original graph has arbitrary row degrees.

## 4. Quantitative defect cuts at M; finite exclusions near the two terminals

For a bipartite subgraph of J on a columns and b rows, let d_A=∑(3-deg)^+ on columns and d_B on rows. Retain min(3,deg) incidences at each row. The one-free and two-free polynomial estimates of incidence_packing.md give

    d_B >= 2(b-a)+2                       (one free column);
    d_B >= 2(b-a)+4                       (two free columns, a>=5).

In the second case (6) supplies the pair; the projection proof in that note prunes at most two free leaves, whose free sites are nonadjacent, giving a nonempty smaller graph with at most two defects if there were a nonzero selected solution. The same estimates are valid with colors swapped. They are comparisons below M as long as both active projected sides are smaller than J.

Hence if both bipartite parts have at least five sites their total deficit is at least eight. Even if part sizes were not specified in advance, any bipartite subgraph of order at least 20 with total deficit at most eight must have both parts at least six: the one-free bounds in both directions give imbalance at most three, so the smaller part is at least nine. If one part is empty, the low deficit hypothesis plainly fails for order 20. Therefore for such a bipartite subgraph total deficit is at least eight. In the equality case **every** trim has degree at least two at every column: to test a column choose the free pair avoiding it via (6), and the polynomial product must use all available quadratic degrees. A degree-zero or degree-one constrained column could supply at most a linear term, contradicting equality. The same is true for rows after reversing.

Consequently for a least M witness J with bivalent s,t:

* J itself is not bipartite (total deficit two). Nor is the exterior J-{s,t} bipartite, since deleting nonadjacent s,t loses only four edges from the rest and leaves total deficit at most four.
* J-{s,t,w} cannot be bipartite if w has degree three: the total deficit of the exterior is at most seven. Both uses have exterior order at least 20 by the principal's verified M≥24.
* If w has degree four and J-{s,t,w} is bipartite, its deficit must be exactly eight, with every lost edge charged. In particular all eight boundary incidences are at distinct original cubic sites: a shared low inward endpoint would leave degree one, excluded by equality, and a lost incidence at an original high site either would be wasted or take at least two edges to create just one deficit. Any incidence between the deleted sites also wastes boundary capacity. The remaining graph has exactly eight bivalent sockets; every high site there has only original cubic non-socket neighbors, and two high sites on the same side cannot share a retained neighbor, by the all-trims degree condition. This is a strict equality regime for further finite projection.

These are finite necessary conditions, not a claim that every such graph admits a bipartite exterior after a bounded number of vertex deletions. 

## 5. Verification

The native JavaScript `Shadow223.js` enumerates all exact pair covers of a four- and five-column complete shadow by rows of size two or three, and checks distinct-row alternating 8-cycles literally. It finds five covers for four columns, four avoiding an 8-cycle, and all 26 covers for five columns contain an 8-cycle. It also checks the degree-deficit threshold arithmetic over small sizes. Section 1 uses the same leaf-open block and single-apex fold construction tested in [Pass 222](Pass-222.md), but now the finite comparison is at M, so no monochromatic requirement or Ramsey theorem is used. None of these controls proves the non-effective many-hub constant numerically. All conclusions remain conditional restrictions or true comparisons at a fixed finite minimum, and no unrestricted contradiction has been obtained.
