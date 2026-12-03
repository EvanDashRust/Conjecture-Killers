# Physical terminal spectra at sparse two-edge cuts

## Result and status

Assume $G$ is of minimum order among **all** finite nonempty simple undirected graphs of minimum degree at least three having no simple cycle of length $2^k$ for $k\ge2$. Let two distinct edges separate $G$ into connected shores, with distinct seam endpoints on each shore. On either shore $P$, let $S(P)$ consist of lengths in edges of its vertex-simple paths between its two seam endpoints. Then

$$
 S(P)\not\subseteq A,\qquad A=\{4,7,8,9,10,14\}.
$$

There is no upper degree, expansion or order bound in this exclusion. The structural reduction is a written proof. Its finite cases have exhaustive executable checks. The principal 14-edge case also has a separately implemented checker using a different test for admissible ears. The larger exceptional cases use the literal checker. No new Lean proof or kernel replay is claimed.

Relative to commit fbda9ff4, this excludes a physical realization of the numerical obstruction in the earlier series-parallel argument, even allowing a subset of its proposed lengths. The earlier arithmetic about the menu remains valid. A separate written reduction gives a full minimum-degree comparison for a fixed bound on the longest terminal path, with an explicit dependence on that bound. [Earlier arithmetic obstruction](ShortArmPhysicalIncidences.md) · [Bounded-span comparison](BoundedTerminalSpanComparison.md)

## From global minimality to one rooted shore

The graph is connected by leastness. For an articulation $w$, let $U$ be a smallest component of $G-w$, of order $m\le (|G|-1)/2$. If $w$ has at least three neighbors there then $U+w$ already has full minimum degree. If it has one, two copies of $U$ identified at that neighbor have full minimum degree and order $2m-1$. If it has two, wedge two copies of $U+w$ at $w$, at order $2m+1$. Each wedge is simple and its simple cycles stay in one copy. Leastness leaves only equality in the last case. There are exactly two equal components, each with two contacts at $w$. A second articulation would have a component larger than half of $G-w'$ at that new articulation $w'$. Consequently $w$ is unique, and each component together with $w$ forms one block.

The two connected shores yield a cycle through both seam edges, so both are in one 2-connected block $J$. In $J$ all vertices have degree at least three except for a possible articulation of degree two. Restrict a shore to the block, with terminals $s,t$. The physical terminal spectrum is unchanged: any excursion into an attached block would use its unique articulation twice. The simple cap obtained by adding $st$, keeping a physical copy if already present, is 2-connected. Indeed after deletion of any one vertex a surviving path in $J$ can replace any excursion through the opposite shore with $st$; if a terminal was deleted, a simple path between surviving sites cannot leave and return through the sole surviving terminal. A two-site shore is impossible, since both its terminals would have degree below three in $J$. Each terminal loses exactly one seam edge. Thus the capped-shore argument needs only the following two cases in the **physical** shore before capping.

- Both terminals have degree at least two. All interior sites have degree at least three, with at most one degree-two exception.
- One named terminal has degree at least one and the other at least two. All interior sites have degree at least three. Reversing the terminal names covers an exception at the other end.

The cap is used for connectivity only. The checker traverses solely the physical edges. A real edge $st$ would itself give length one, already outside $A$. [Earlier block argument](BothSeamShoresConsecutive.md)

## Exhaustive local certificate

Suppose a dyadic-free shore in one of these two cases had its spectrum inside $A$. Take a longest physical $s,t$-path, of length $b\in A$. Start with that path as the current physical graph $K$. Its cap is a cycle. At an unsatisfied vertex $u$, any actual unused incidence in the proposed shore must supply one of the following extensions.

1. An unused edge goes directly to another site of $K$. Add it as a chord.
2. It enters a component outside $V(K)$. That component must attach to $K$ somewhere besides $u$, since the full cap is 2-connected and both terminals already lie in $K$. From the unused incidence take a simple path through the component to another attachment $v$. Its interior avoids $K$.

In both cases an ear runs between distinct sites and its interior consists of fresh vertices. The extended cap remains 2-connected. In a 2-connected graph any two distinct edges lie on a common simple cycle (subdivide them and apply 2-connectivity). Apply this to an ear edge and the cap edge $st$. After removing $st$ the resulting terminal path uses the whole ear, so its length is at least the ear length. If an ear is a new direct physical $st$, its one-edge path already fails the menu. Every possible ear therefore has length at most $b$. A unit chord cannot duplicate an existing physical edge. Loops and repeated vertices are excluded throughout.

For each possible endpoint and ear length, the literal checker constructs all its physical edges. It rejects the extension if it has a terminal path of length outside $A\cap[1,b]$ or if the first new edge lies on a dyadic cycle. Every new cycle uses that first edge. All path traversals use a visited-vertex set. The checker may choose any unsatisfied site, so it takes one with the fewest surviving extensions. In the one-spare case it can also declare that site to be the single exceptional interior vertex if the exception is still available. An exception introduced later is covered by the same rule. Starting with vertices of a known hypothetical shore, at least one branch would always remain on that shore until all obligations were met. A search with zero saturated leaves, zero depth stops and zero budget stops consequently excludes all orders.

| Longest path $b$ | One terminal may have degree one, nodes / dead ends | One interior may have degree two, nodes / dead ends |
|---:|---:|---:|
| 4 | 1 / 1 | 3 / 2 |
| 7 | 4 / 3 | 14 / 9 |
| 8 | 23 / 14 | 171 / 100 |
| 9 | 106 / 59 | 504 / 298 |
| 10 | 215 / 122 | 3,705 / 2,084 |
| 14 | 88 / 52 | 432 / 276 |

All twelve displayed runs completed. The saved log also retains two earlier depth-limited attempts at 9 and 10. For two exactly bivalent terminals at $b=14$, a Python search computes lengths from two simultaneously disjoint physical outside paths and a proposed ear. Its 61 nodes and 38 contradictions match the independent literal traversal. Two preliminary probes of different archived menus, starting at 16 and 32, had open branches at their node limits. They give no further exclusion. [Disjoint-path checker](sparse_menu_ears.py) · [Literal checker](sparse_menu_ears_literal.js) · [17 run records](sparse_menu_ears_literal.json)

## A winding cycle and a physical negative control

On the opposite shore $Q$, suppose there are five distinct junctions $v_0,\ldots,v_4$ from one terminal to the other. For each successive pair there are two paths, with respective lengths $(2,3),(2,11),(2,12),(2,12)$. All eight interiors are pairwise disjoint, and none contains a junction. Consecutive pairs share just their common junction; no extra joining edge is counted. Extra host edges are allowed. Choosing one route in each pair gives 16 actual simple paths, realizing exactly these ten lengths within the displayed subgraph:

$$
 B=\{8,9,17,18,19,27,28,29,37,38\}.
$$

Among lengths $1$ through $14$, precisely the members of $A$ miss all dyadics in $\ell+B+2$. Thus the following restricted cut configuration is impossible in a globally least counterexample: the longest terminal path on $P$ has length at most 14, and $Q$ contains those four pairs. Indeed take the newly forced $\ell\notin A$ and a compatible physical $Q$-path. The two shores are disjoint, their terminals are distinct, and adding both actual seam edges yields a single simple dyadic cycle. The two rooted sides may have unequal or poor expansion.

The degree hypothesis can be tested on an explicit connected graph. For $P$, take four internally disjoint terminal paths of lengths 4, 8, 10 and 14. Attach an additional one-edge prefix from $s$ to a new fork; from the fork run two internally disjoint paths of lengths 6 and 8 to $t$, otherwise disjoint from the four original paths. For $Q$ use the displayed chain. Join corresponding terminals with two edges. Here $S(P)=A$, $S(Q)=B$. The physical edge list has 90 vertices, 99 edges and 82 vertices of degree two. Its 115 simple cycles avoid all of 4, 8, 16, 32 and 64. This records precisely what fails if interior degree obligations are dropped. A second audit enumerates all 1,024 binary cycle-space elements and selects connected 2-regular supports. It agrees with the direct vertex-simple cycle count at every length. [Edge list and complete counts](sparse_seam_witness.json) · [Construction and path checker](sparse_seam_witness.py)

## Independent comparison-surgery check

Four actual piece palettes were used to construct the three-copy comparisons and their physical hosts. Direct enumeration of comparison cycles agreed cycle-for-cycle with a separate enumeration by ports. Among 219 dyadic comparison cycles, 147 decode to a checked simple cycle of identical length in the physical host. The other 72 give the alternative in the written theorem: two physical off-hub transit lengths whose sum is dyadic. Such a pair alone does not assert an equal-length cycle in that host. The tests include identification of a common pole-hub edge, coincident unused outside poles, and the two- and three-summand wedge cases. The explicit hosts have minimum degree at least three and contain dyadic cycles. This verifies the transfer classifications on the four palettes. The universal three-piece argument remains written. [Construction and verification](three_parallel_transfer_check.py) · [Witnesses and counts](three_parallel_transfer_check.json) · [General theorem](ThreeParallelHubComparison.md)

## Replay and continuation

From the restored research root, run the following without disabling Python assertions. This run used Python 3.14.7 and Node 24.22.3, with standard libraries only.

    python work/shore_push/sparse_shore_replay.py

The replay compares every literal record, checks the independently derived 61-node tree, rebuilds the explicit seam graph, checks its entire cycle space, and validates the four comparison palettes. [Replay entry point](sparse_shore_replay.py)

**Dependency map.** Global leastness implies the block and deficiency alternatives. Cap connectivity and a longest terminal path imply exhaustive ear branching. The completed branches exclude $A$. The opposite physical chain and two real seam edges turn this exclusion into a winding cycle. Independently, boundary neighbor selection and the published circumference bound give the order estimate for bounded terminal span. The three-piece palette check is independent of both proofs. The previous fixed-expansion and bounded-mean-wall statements retain all their original hypotheses. [Fixed-expansion reduction](UnrestrictedExpanderFullComparison.md) · [Wall reduction](EightFreeWallDescent.md)

**First remaining implication.** For general sparse shores, the degree conditions do not yet give either the four specified switches or a substitute at the required length scale. The longest path may grow with order, and the two shores can grow at different rates. Neither the new order bound nor separate choices of near-dyadic paths produces a common exact sum. Graphs without a distinct-ended two-edge cut remain outside this descent.

**First lemma to test next.** Start with the branch of comparable large spans $15\le b_P\le b_Q\le2b_P$. Choose longest terminal spines on both sides. For an ear with endpoints on one spine, record the number of old spine edges it replaces minus its physical length. These losses are nonnegative. Restrict to ears with disjoint replaced intervals and mutually disjoint interiors off the spine, so that taking any subset gives one simple terminal path. Test whether some choice of longest spines and such ear families has a subset of losses summing to $b_P+b_Q+2-D$ for a dyadic $D\le b_P+b_Q+2$, or whether the unused third incidences admit a strictly smaller induced comparison preserving all degrees. The empty subset covers an already dyadic winding. This proposed disjunction is unproved. A first falsification test should use actual cut graphs and list the longest spines and simultaneous families on both shores. If it fails, record whether the needed path must reorder the spine contacts. This test would address a range of scales at once; a proof for it would still leave strongly unequal spans and graphs without this cut.
