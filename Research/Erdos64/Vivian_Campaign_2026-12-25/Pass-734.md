# Pass 734 — unrestricted contacts in mixed dense triangle cells

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass removes the short-port assumption from Pass 733's mixed dense-cell expansion. For any induced region U of a true minimum whose triangle contact graph is tiled by disjoint cycles of lengths 5, 9 and 10, with maximum induced physical degree at most three, **regardless of how the cell ports reconnect**, we now obtain
$$
                      \boxed{|N_H[U]|\ge(1+1/6720)|U|.}
$$
The proof prices even the long-distance contacts that escaped the preceding forest theorem. An independent-set argument extracts a true forest from the actual intercell contact edges, and every discarded contact is charged quantitatively. The bound is a new unconditional-in-contact-pattern result for this structural class, not a universal expansion theorem for all balls.

## 1. Graph model and compatible contacts

As in Passes 732–733, H is a true order minimum in the ordinary or one-defect dyadic-free class; secondary edge minimization is permitted. The induced region U is partitioned into t actual vertex-disjoint triangles, each physical triangle vertex having at most one contact to other triangles inside U. Their contact graph Q is simple of maximum degree at most three (a double contact between port-simple triangles gives an actual square). Any cycle in Q of length d realizes all physical cycle lengths in [2d,3d]; hence Q is free of every cycle length in the bands [2P/3,P], P=2,4,8,... .

Select disjoint Q cycles with lengths L in {5,9,10}. They are induced: any chord produces a cycle of forbidden order 3,4,6,7 or 8. A cell consists of its Q cycle and the 3L physical vertices of its triangles. Different edges leaving a cell have different endpoints in its Q cycle, since the two cycle edges already consume two of each Q vertex's at most three incidences.

For two actual intercell edges meeting at a cell, call the pair **compatible** if their shorter cyclic port distance d satisfies:
* L=5: every pair (d≤2);
* L=9: d≤3;
* L=10: d≤4, i.e. their ports are not opposite.

Unlike Pass 733, there is no assumption that all contacts are compatible. Compatibility is a rule for selecting a subset of contacts. We first sharpen the forest theorem for such subsets.

## 2. Forest theorem with non-opposite decagon ports

Consider a multigraph on selected cells whose edges are chosen actual intercell edges, with all chosen pairs at every cell compatible. A cycle through k distinct cells, including k=2 for a parallel pair, has an actual simple Q realization of every length
$$
 A+\sum_{i\in I}\delta_i,\qquad
 A=\sum_i(1+d_i),\quad
 C=\sum_i(1+L_i-d_i),\quad
 \delta_i=L_i-2d_i.
$$
The cell bodies are distinct, the two selected port endpoints in each are distinct, and the internal arc choices independently use the two sides of that actual cycle. Thus the full subset-sum spectrum is physically realizable. Its endpoints are A,C and its maximum gap is at most eight. All nine allowed transition types have nonnegative margin C_i-4A_i/3. The exceptional types (5,2) and (10,4) contribute respectively (increment, margin)=(1,0),(2,1/3); all seven others have margin at least 5/3, as in Pass 733.

For k≥16, divide into cases.

* At least seven occurrences of (5,2): their increments fill [0,m] with m≥7. Adding any remaining increment at most eight preserves a complete integer interval, hence the full spectrum contains every integer from A to C. Since C≥4A/3 it hits a forbidden band.
* At most six occurrences of (5,2), and m≥4 occurrences of (10,4): begin with offsets {0,2,...,2m}, range length at least eight and maximum gap two. Adding an increment at most eight forms the union with a translate whose range overlaps the old range. Both sets have gap at most two, so the union has gap at most two. To see this rigorously, each of the overlapping ranges is covered by intervals of length two starting at its attained points (and the final point); there is no uncovered gap longer than two inside the union range. Induct over all remaining increments. If m≥6, the margin C-4A/3 is at least two. If m is four or five, at least one of the other seven types occurs (because k≥16 and at most six occurrences of (5,2)); the margin is at least four thirds plus five thirds, hence at least three.
* At most six occurrences of (5,2) and at most three occurrences of (10,4): at least seven other transitions give margin≥35/3, more than eight. The original maximum gap at most eight suffices.

In the last two cases A≥2k≥32. If A belongs to a forbidden band, we are done. Otherwise choose the least dyadic P≥A, so A<2P/3<4A/3. The band [2P/3,P] has width P/3≥A/3≥8. Its intersection with [A,C] has length at least the relevant gap bound (two or eight), since C≥4A/3 plus that gap bound. Hence it must contain an attainable length. For the first case the same band argument, with a filled integer interval and possibly zero extra margin, applies as in Pass 733.

For k=2,...,15 we exhaust the multisets of the nine types, compute the exact reachable subset sums by bitset unions, and check the forbidden bands. The number of multisets for these consecutive values of k is
$$
45,165,495,1287,3003,6435,12870,24310,43758,75582,
125970,203490,319770,490314.
$$
All 1,307,494 have forbidden lengths. The finite calculation is deterministic and exact, and supplements the analytic unbounded argument above. In particular no selected parallel pair survives.

We have proved:

**Every subset of actual intercell edges whose pairs are compatible at every selected cell forms a simple forest, of at most k-1 edges.**

This is a statement about a selected subset, not the full contact multigraph. The previous real near-antipodal countercontrol is still valid.

## 3. Actual contact-conflict graph

Form a new *simple* graph F. Each vertex is one actual intercell edge in Q (even if another edge has the same two cell labels). Join two vertices in F when their contacts are incompatible at some shared cell. The selected contacts of any independent set of F satisfy the forest theorem of Section 2. Therefore, if k≥1 selected cells exist,
$$
                              \alpha(F)\le k-1.                \tag{1}
$$

The incompatibility graph among the actual incident contacts at a 9-cell is an induced subgraph of the 9-cycle obtained by stepping distance four at a time around its 9 ports. At a 10-cell it is a matching of opposite ports, and at a 5-cell it is empty. Thus the contributions to a conflict degree from an endpoint of length 5,9,10 are respectively capped by 0,2,1; F has maximum degree at most four. Parallel contact edges do not invalidate these bounds: adjacency in F is counted only once.

We also have a sharp description of all triangles of F. First consider any pair of distinct intercell edges with the same two cell labels (actual parallel contacts). With no compatibility restriction, the two-body spectrum above applies using the eleven possible types (5,1/2;9,1/2/3/4;10,1/2/3/4/5). The finite check of all 66 unordered type pairs finds just one surviving arrangement, namely (5,2) and (10,5). Thus two parallel edges necessarily join a 5-cell and a 10-cell; their conflict can occur only at the 10-cell, and at those opposite ports each edge already has its unique conflict there. They cannot both conflict with a third edge at the 10-cell, and no conflict occurs at their 5-cell. In fact such a parallel pair cannot belong to any triangle of F.

For three conflict-adjacent contacts without parallelism, their underlying distinct cell pairs are pairwise intersecting two-element sets. They either have a common cell or form a triangle of three distinct cells. The common-cell case is impossible since the local conflict graphs are triangle-free. In the second case each transition is incompatible, i.e. (9,4) or (10,5). With r transitions of the first type, the shortest realized Q cycle length is 18-r. If r≥2, this is 15 or16, forbidden. Thus r≤1. Every triangle in F includes a vertex representing a 10-to-10 contact. Its conflict degree is at most two, so its closed neighborhood is exactly that triangle (including after any earlier vertex deletions).

This local structure lets us handle the triangles rather than assume the entire F is triangle-free.

## 4. Degree-sensitive independent-set bound, with proof

We use the following elementary form of the triangle-free degree-sensitive independence inequality. For a triangle-free finite graph J of maximum degree at most four,
$$
 \alpha(J)\ge\sum_{x\in V(J)}f(d_J(x)),
 \qquad
 f(0)=1,\ f(d)=\frac{1+d(d-1)f(d-1)}{d^2+1}.
$$
The five values are respectively 1, 1/2, 2/5, 17/50 and 127/425. This is the familiar Shearer-type independence recurrence; the needed special case is proved here so no external result is required.

The differences Δ(d)=f(d-1)-f(d), 1≤d≤4, are positive and decreasing (exact arithmetic). Induct on |V(J)|, with the empty graph trivial. For any v, when deleting its closed neighborhood N[v], the lost f-weight is at most
$$
 L(v)=\sum_{x\in N[v]}f(d_x)
   -\sum_{x\notin N[v]}|N(x)\cap N(v)|\Delta(d_x).
$$
Indeed the surviving degree can drop by several units, and the decrease in degree increases f-weight by at least the number of lost edges times Δ at the original degree, by the decreasing-difference property. A surviving isolated vertex has no contribution to the second sum and needs no Δ(0).

Sum these upper bounds over all v. The first sum yields Σ_x(d_x+1)f(d_x). For the second, triangle-freeness means that for each neighbor y of x and each v∈N(y) other than x, x is outside N[v], so it contributes once to this incidence calculation. Consequently the second sum is
$$
  \sum_x\Delta(d_x)\sum_{y\in N(x)}(d_y-1).
$$
On each undirected edge xy, the paired terms are at least
$$
 (d_x-1)\Delta(d_x)+(d_y-1)\Delta(d_y),
$$
since the crossed expression minus the displayed expression is (d_y-d_x)(Δ(d_x)-Δ(d_y))≥0. Therefore
$$
 \sum_v L(v)\le
 \sum_x\{(d_x+1)f(d_x)-d_x(d_x-1)\Delta(d_x)\}
 =|V(J)|.
$$
The last equality is the recurrence, with isolated vertices contributing exactly one. Some v has L(v)≤1. Apply the induction hypothesis to J-N[v] and add v to its independent set. The remaining weighted sum has decreased by at most one, proving the claim.

## 5. Weighted selection pays for every actual contact

Give a cell of length L the endpoint weight a_L:
$$
                  a_5=14/55,\quad a_9=8/55,\quad a_{10}=7/55.
$$
A conflict vertex for an actual edge between L- and M-cells has weight w=a_L+a_M. This weight is no larger than f(c_L+c_M), where the conflict degree caps c_5,c_9,c_10 are 0,2,1. Verify the six unordered endpoint cases directly: for example w(5,9)=22/55=2/5=f(2), and w(9,9)=16/55<127/425=f(4). Since f is decreasing, the inequality remains true for its actual, possibly lower, conflict degree.

While F contains a triangle, choose its 10-to-10 conflict vertex established above, add that vertex to an independent set, and delete its closed neighborhood (the triangle). In a triangle of three 10-cells the total deleted weight is 6a_10=42/55; in a triangle of one 9-cell and two 10-cells it is 2a_9+4a_10=44/55. Both are less than one. The triangle classification is hereditary under vertex deletion. Each selected vertex has no neighbors remaining, so all selected vertices can be combined with an independent set of the final triangle-free remainder.

In the remainder, the degree-sensitive bound of Section 4 supplies an independent set of size at least the sum of the remaining contact weights. The earlier selected triangle vertices each paid at least the entire deleted weight. Hence
$$
 \alpha(F)\ge\sum_{e\in V(F)}w(e)=\sum_i a_{L_i}p_i,
$$
where p_i is the number of actually used intercell ports of selected cell i, counting every real edge, whether or not selected for the forest. Combining with (1) proves the unrestricted contact-incidence bill
$$
                       \boxed{\sum_i a_{L_i}p_i\le k-1.}       \tag{2}
$$
This is what defeats the near-antipodal loophole. Even the edges that cannot coexist in the forest have a definite price, from the small degree and triangle structure of their actual conflicts.

## 6. From weighted contact bill to physical radial expansion

First suppose all t triangles of U are covered by selected 5/9/10-cells. Let h_i count the canonical free ports of cell i without an intercell contact, at which we choose one actual exterior edge to B=N_H(U)\U. The only possible missing such edge is at the genuine bivalent defect; at most d_0≤1 ports lose their demand. Each cell has L_i such ports, because Q's two internal cycle edges at each triangle use distinct physical triangle vertices. Any ordinary free port without an intercell contact must have an actual neighbor in B by its ambient minimum degree. The induced degree cap makes these incidences port-simple within U, without requiring a degree cap on B. Equation (2) yields
$$
 \sum_i a_{L_i}h_i\ge\sum_i a_{L_i}L_i-k+1-14d_0/55.          \tag{3}
$$

Recall the actual power-path test from Pass 733: a 5-cell with at least two selected exterior ports, or a 9/10-cell with at least three, contains a physical path of length 6 or 14 between a pair of them. The available interval for d Q edges along a chosen direction is [2d+1,3d+2]. For 5-cells use direction two if nonadjacent, four otherwise. For 9-cells some pair is nonadjacent and directions two, six, four handle shorter distances two, three, four respectively. For 10-cells a same-parity pair has distance two or four. Appending the two exterior edges produces an actual power-8 or power-16 path with interior in that cell. The equal-power path projections of Pass 732 apply: each bank has at most 2b paths by order-minimality and the genuine lifting of cycles on distinct exterior labels. Distinct cells have disjoint interiors; the same label and repeated pair obstructions are real forbidden cycles. Thus if q is the number of qualifying cells, q≤4b.

Set m_5=1, m_9=m_10=2, the maximal h_i of a nonqualifying cell. The endpoint weights were chosen so that
$$
                a_L(L-m_L)=56/55\quad(L=5,9,10).
$$
Each qualifying cell therefore contributes at most 56/55 above the baseline, even if every one of its ports has an exterior edge. Hence
$$
 \sum_i a_{L_i}h_i\le \sum_i a_{L_i}m_{L_i}+(56/55)q.
$$
Combine with (3), obtaining
$$
                 56q\ge k+55-14d_0,\qquad
                 224b\ge k+55-14d_0.                         \tag{4}
$$
Since the physical volume u=3t is at most 30k, we conclude
$$
              \boxed{6720b\ge u.}                             \tag{5}
$$
The entire proof allows arbitrarily placed intercell contacts of every possible shorter cyclic distance. It also allows arbitrarily large degrees of exterior labels. It does not require low internal density. For a proper actual distance ball satisfying the tiling premise, b is precisely its next distance-layer size, proving the fixed multiplier 1+1/6720 on that class. Consecutive balls with this structure permit iteration.

The larger constants of Passes 732–733 remain valid under their stronger hypotheses. The achievement here is eliminating their short-port restriction, not improving the best constant on already covered cases.

## 7. Partial coverage and small internal degree excess

If only s of the t triangles lie in the selected cell packing (k≥1), contacts to unselected triangle labels can consume at most 3(t-s) additional canonical ports, since Q has maximum degree three. Each has weight at most 14/55. The same weighted accounting gives
$$
            \boxed{224b\ge k+55-42(t-s)-14d_0.}
$$
Writing theta=s/t and using k≥s/10 yields
$$
 b\ge\frac{421\theta-420}{6720}\,u+\frac{55-14d_0}{224}.
$$
Thus fixed relative growth holds even for incomplete coverage, when theta>420/421 uniformly away from the threshold; the threshold is conservative.

For a fully designated 5/9/10-cell tiling of triangle bodies in U with internal excess E=Σ_{x:d_U(x)≥4}(d_U(x)-3), remove every designated cell containing such a vertex. At most 30E physical vertices are lost. The retained induced region U0 has maximum internal degree at most three, and its retained designated cell cycles still exist and are induced by the band restriction. No condition on retained intercell port distances is needed. Since its boundary lies in B or the discarded region, (5) yields
$$
             b+u-|U_0|\ge |U_0|/6720,\qquad
             \boxed{6720b\ge u-201630E.}
$$
The empty retained case is trivial. This permits a small positive density of genuine internal excess while retaining a fixed growth factor.

## 8. Scope and next problem

This pass establishes a true fixed-rate dense radial regime for all contact arrangements within the specified triangle/5-9-10 tiling. It does not infer that every slow-growing ball admits such a packing. The next structural task is to force much broader cell coverage, or to price the residual triangle bodies and other motifs without requiring them to belong to these cycles. The contact-conflict argument shows a general method for retaining diverse physical routing while bounding the cost of incompatible pairs.

The finite transition-spectrum classification is exact and reproducible, with rigorous unbounded cases and a self-contained degree-sensitive graph inequality. It is not a Lean end-to-end proof of Erdős #64. The unrestricted fixed radial multiplier, the radius-seven floor (five radius-six arrangements remain), and unrestricted vertex and circumference ceilings remain open.

[Deterministic checker](check_pass_734.js), [receipt](check_pass_734.txt): 1,307,494 expanded forest spectra; 66 parallel spectra; four far-triangle cases; exact degree recurrence, weights and charges; 6,222 small triangle-free graphs as supplemental independent-set controls; 4,392 final port bills.
