# A contact budget after omitting parts of the exterior

This is a finite form of the [signed-tree comparison](proper_pair_trees.md) that can be applied after splitting physical regions. It allows both missed contacts and a disconnected collection of resources that may fail to restore 2-connectivity. The lower and upper prices are actual tests in the intended application. In particular we allow two units of shortfall from doubling on some pairs. The [arbitrary tree application](all_terminal_trees.md) needs both this allowance and the damage charge.

## Hypotheses

Let S be a finite connected simple dyadic-free core of order below the one-defect minimum N, with distinct sites s,t. Every vertex and edge is on some simple s,t path in S. Assume diameter at most L and circumference at most \(2L\), with integer \(L\ge1\). Each resource Y lists \(t_Y\ge2\) distinct contacts in S. For each pair \(e=ij\) listed by that resource offer an integer interval
\[
                  [\ell_e,2\ell_e+a_e],\qquad
                  \ell_e\ge\max(5,2L),\qquad a_e\ge-2.
\]
For any choice of at most one pair from each resource, add those pairs as edges to S. Every simple circuit, including two parallel edges, must avoid dyadics when all offered lengths on its added edges are chosen independently. Original edges have unit price. In particular, this holds for actual proper passages inside resources with disjoint open interiors across resources. Menus of different pairs of a **single** resource need never be realized together.

Let z be the number of bivalents in S, other than s and t, that are **not listed** by any resource. There is no connectivity assumption after removing a vertex of S. For each Y take the feasible weights x of the [contact cut program](proper_pair_trees.md#a-tree-of-signed-charges) on its complete graph. They are nonnegative with unit degree at each contact and weight at least one across each nonempty proper cut. For two contacts the sole pair has weight one.

**Claim.** Under the [block comparison](component_offsets.md#loads-in-the-light-blocks) and its site-deficit inputs,
\[
  \boxed{\displaystyle
     \sum_Y\left(1+\min_{x\ {\rm feasible}}\sum_{e\ {\rm in}\ Y}x_e a_e\right)
                  \ \le\ 2z .}                                   \tag{1}
\]
In particular, if \(a_{ij}=A_i+A_j\) within each resource, the contribution is \(1+\sum_{i\in T_Y} A_i\), even if some \(A_i\) are negative. The weights count each contact once. The minimum in (1) is a safe lower estimate, and the proof actually works with the weights optimizing the paid offsets below.

## A two-unit deficit and the boundary case of three visits

For a single pair let \(d_e,b_e\) be its shortest and longest core returns. Successive core flips cost at most \(2L-2\), by the [return argument](proper_pair_trees.md#a-test-using-at-most-one-pair-per-region). Occupied bands for the return are separated by at least \(\ell_e+a_e+2\ge2L\), so the power \(D_e\) immediately below the cycle interval is the same for all those returns. With \(r_e=D_e-\ell_e\), integrality gives
\[
                 0\le r_e<d_e\le L,\qquad
                 b_e\le2r_e-a_e-1\le2r_e+1 .                    \tag{2}
\]
The zero possibility uses \(b_e\ge1\). Here an offered pair can be parallel to a core edge.

Consider a tested circuit using k chosen pairs I and y unit edges, with preceding power D. Put \(R_0=D-\sum_I\ell_e\). The two strict tests give
\[
                    (y-2k+1)/2\le R_0\le y-1 .                   \tag{3}
\]

For \(k\ge2\), extend the circuit's unit edges and any singleton unit portions to a spanning tree of S. Every used unit edge is on the tree route for at least one pair of I, by parity of the circuit across its fundamental cut. **Each pair route also needs an edge outside the used unit edges**, since the pair joins two distinct components of the circuit after the k pairs are removed. This last assertion includes \(k=2,y=0\). Counting tree-route lengths with multiplicity therefore gives
\[
                     y+k\le\sum_I b_e,\qquad y\le2\sum_I r_e .
                                                                    \tag{4}
\]
For \(k=2\) it follows from (3)–(4) that
\[
          \left|D-\sum_I D_e\right|\le\sum_I r_e+1
                                  <\min_{e\in I}D_e .
\]
The two powers agree and D is their sum. Indeed a sum of unequal powers misses every power by at least the smaller one. Thus \(y\ge1+\sum_I r_e\). This excludes identical pairs in different resources. The same lower test also holds for \(k=1\) by (2).

Suppose a shortest list circuit in number of pairs among those with at least three exists. As in [the connected exterior argument](connected_exterior.md#power-arithmetic-for-one-two-and-three-links), connections in S between the disjoint unit portions, internally off the circuit, give a connected adjacency graph of the portions. Every such connection splits into two simple circuits with positive pair counts. Minimality forces \(k=3\), since at four only opposite adjacencies could be used. Two distinct adjacencies then force all three individual powers to be the same P.

Here the one-unit proof of [Vivian 353](https://github.com/EvanDashRust/Conjecture-Killers/blob/6234ebf61dc7a75367705c2f27485ab8fb6ce45e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-353.md) needs an additional step. Equations (3)–(4) give
\[
       -\sum_I r_e-2\le D-3P\le\sum_I r_e-1,\qquad
       \sum_I r_e+2\le P-\ell_f+2(L-1)+2\le P \quad(f\in I).
\]
The only possible power is \(D=2P\), with equality throughout the lower estimate. Necessarily all \(\ell_f=2L\), all \(r_f=L-1\), \(R_0=-2\), and \(y\le1\). Also \(L\ge3\) by \(\ell_f\ge5\). Take a shortest S-connection between **any two different** unit portions, minimizing over the three choices. It has length at most L and its interior avoids the circuit. The two-pair side of its split uses at most \(L+1\) unit edges but needs at least \(2(L-1)+1\) by the two-pair test. This is impossible. We have proved
\[
              k\le2,\qquad y\ge1+\sum_I r_e                    \tag{5}
\]
for every tested circuit with \(k\ge1\).

## Restore connectivity only inside a block

Adjoin to S a private star on the contacts of each resource, also for two contacts. Call the auxiliary graph P. Its centers are not articulations, because S stays connected without them. Any articulation is in S and separates s,t. Indeed each remaining vertex of S can still reach one of s,t along a surviving part of a simple s,t witness, and every center has a surviving contact. Neither s nor t can be an articulation by the same argument. Hence the blocks of P form a chain between s and t, allowing bridges and the case of a single block. Each whole star belongs to one nonbridge block.

Fix a block containing stars and let p,q be its two chain ends. Let U be the part of S in this block, with all its original unit edges there. It is connected, and all its vertices and edges lie on simple p,q paths in U. In fact a witnessing s,t path in S traverses the block between these ends and cannot leave and return. Distances between sites of U are unchanged for the same reason. Every bridge of U separates p and q. At most \(z_U\) interior sites need extra marking, the originally unlisted nonterminal bivalents within the block and off its ends. Any interior site has its full S star and all its listed contacts here. The interiors are disjoint between blocks, so \(\sum z_U\le z\). No terminal assertion from another order comparison is used for p or q.

If U has just two sites there is just one resource, a single pair by the duplicate exclusion. It has a unit return, so (2) forces \(r_e=0,\ a_e=-2\). Its contribution is negative. Otherwise use the following argument on U.

## Payment for the missing sites

Let h be the number of resources in the block and \(T=\sum_Y t_Y\) there. Set
\[
                   c_e=r_e+1/2\quad(h\ge2),\qquad
                   c_e=r_e+1\quad(h=1).
\]
Equation (5) gives \(y\ge\sum_I c_e\) in this block. Use [the signed-tree program](proper_pair_trees.md#a-tree-of-signed-charges) on each resource, minimizing the c-sum. Replace the stars by its trees and call the result H. The same deletion test shows 2-connectivity, since replacing the paths of a star by leaf-to-leaf paths avoids every other contact. A direct tree edge for a two-contact resource can now be parallel to one unit edge. A two-edge circuit is covered by the price test, and all unit subgraphs used in order comparisons are simple.

Keep the notation \(R,\Lambda,B\) from [the tree proof](proper_pair_trees.md#dual-payment). R is total charge on the tree edges. The retained cuts cross one tree edge each, have total mass \(\Lambda\ge R\) and unit-edge loads at most one. The argument splitting repeated visits and the odd-cut dual use (5), with no degree condition on the extra marks. Since the optimizing pair weights give every tree edge unit coverage and the charges agree on supported pairs,
\[
  B=\sum_{Y,e}x_e b_e,\qquad
  2\Lambda\ge2R\ge B+T+\sum_{Y,e}x_e a_e
                                     +\mathbf1_{h=1}T/2 .        \tag{6}
\]
Indeed \(2c_e\ge b_e+a_e+2\) with one extra unit for \(h=1\), and the weights of one resource sum to \(t_Y/2\).

We verify the corresponding upper bound. Each nonbridge block K of U with at least three exits contributes at least \(2\Lambda_K\) to B, by [the load argument](component_offsets.md#loads-in-the-light-blocks). The exit weights are at least one by the contact cut constraints and 2-connectivity of H. The same applies to the weight through each unit bridge. At a two-exit block, let \(g_K,j_K\) count respectively the chain marks p,q and the extra damages at sites away from the exits. These sites have at least two unit incidences, so the site-deficit test on the **real** K gives
\[
           B_K\ge2\Lambda_K+1-\lfloor3g_K/2\rfloor-2j_K .
\]
This follows from \(\lfloor3(g_K+j_K)/2\rfloor\le\lfloor3g_K/2\rfloor+2j_K\). A mark off the exits cannot have an incident branch in U or a contact there, so it is paid in at most one such block.

If some \(g_K=2\), there is no bridge and \(2\Lambda\le B+2+2z_U\). Otherwise use the [ordered bridge count](proper_pair_trees.md#exceptional-bridge-count). We give the changes, since simply keeping a missing star and declaring it free here would not suffice.

* A retained cut not splitting the exits of a block can be rounded to place its nonexits with those exits, without changing any link or bridge crossing. It therefore uses at least two bridges or a bridge exceptional with its one link. With b bridges of which \(b_*\) are exceptional, \(2\Lambda\le2\sum_K\Lambda_K+b+b_*\).
* The exceptional bridges separating the contacts of one resource have at most \(t_Y-1\) different partners, by nesting of the p shores. Between successive exceptional bridges with identical partner, a gap containing a contact contains an entire resource which is never split at any exceptional bridge. The partner resource has the same subset at both positions, and any other resource touching the intervening set moves entirely across it. Such inactive resources pay for disjoint gaps, once each. Together with the distinct partners they number at most \(T-h\).
* Each remaining gap has neither contact nor chain mark. If there is a nonbridge block there, it is two-exit with a positive unit before charging \(2j_K\). Indeed an off-chain branch would be behind one site of H. The only two directions to contacts are towards the two sides, each carrying contacts of the split resource. If there is no such block, the intervening portion is a path, possibly one site. Its sites have just the two chain incidences counting the bounding bridges. Thus the gap contains at least one extra damaged site, used by no nonbridge block. Use one unit of its allowance to pay the missing credit. These gap charges are disjoint.

This gives \(2\Lambda\le B+T-h+2z_U\) unless both chain marks caused the one block deficit. In either case
\[
                    2\Lambda\le B+\max(2,T-h)+2z_U .             \tag{7}
\]
Since \(T\ge2h\), (6)–(7) give \(h+\sum x_e a_e\le2z_U\). For \(h=1\), the extra \(T/2\ge1\) absorbs any difference between \(T-1\) and the maximum in (7). This proves the claim on the block. Summing over all blocks proves (1).

The proof uses only tests supported by a **single pair at a time per resource**, even if some numerical charges are negative. The order comparisons are on real unit blocks inside S. The statement allows arbitrarily many ignored exterior incidences at high-degree vertices of the core.

## Controls

The [finite checker](check_damaged_pair_cover.py) generates unit cores from paths of actual blocks and tests simple circuits directly, including parallel edges. Of 2,958 synthetic families, 1,363 passed the interval tests. Among the survivors, 624 used the two-unit shortfall and 1,163 retained an articulation. There are separate boundary controls for the tight zero budget and for a pair parallel to a core edge. See the [receipt](check_damaged_pair_cover.txt) and [independent proof review](damaged_pair_audit.md). These are checks of the argument and its interfaces, without a claim that every synthetic menu comes from a full physical body.
