# Pass 735 — unrestricted dense cells across the next complete allowed length band

1 January 2027 UTC. **Erdős #64 remains OPEN.** We extend the dense radial-expansion theorem to mixed cells of **51, 54, 57, 60 and 63 physical vertices**: a triangle contact graph tiled by induced cycles of lengths 17 through 21. All intercell port distances and exterior degrees are unrestricted. For a complete such tiling with induced physical maximum degree at most three, we prove
$$
                   \boxed{|N_H[U]|\ge(1+1/378378)|U|.}
$$
The constant is deliberately conservative. On the subpalette of lengths 19,20,21 the same method gives the sharper multiplier 1+1/7182.

We also simplify the previous short-contact forest proof enormously: a general spectral observation cuts its finite verification from over a million transition multisets to 244 small recursive calls. The new criterion covers compatible contacts of all eight cell lengths from Passes 734–735 mixed together, with parallel edges explicitly disallowed. An unrestricted contact-weight theorem across both bands simultaneously is not yet established.

## 1. A simpler general forbidden-band intersection

Recall the physical setting of Passes 732–734. A region U of an order-minimum dyadic-free graph H is partitioned into triangles, with induced maximum degree at most three. Its actual triangle contact graph Q is simple, subcubic, and avoids the real bands [2P/3,P] (integer lengths only, P dyadic). Indeed a Q cycle of length d gives every physical cycle length in [2d,3d]. This triangle-inflation reduction is known in the literature on cubic claw-free graphs; our subject here is the boundary-growth inequality, not the novelty of that reduction. See [Nowbandegani et al.](https://arxiv.org/abs/1109.5398) and the more recent [Keerthan/erdos-sweep cubic claw-free census](https://isitsolved.com/journal/2611.00466/claw-free-cubic-counterexamples-to-the-erdos-gyarfas-power).

Consider an actual pack of disjoint induced cycles in Q. For a quotient cycle that traverses distinct cells of lengths L_i, entering and leaving at distinct ports at shorter cyclic distances d_i, the genuine Q cycle spectrum contains
$$
 A+\sum_{i\in I}\delta_i,\qquad
 A=\sum_i(1+d_i),\quad C=\sum_i(1+L_i-d_i),\quad
 \delta_i=L_i-2d_i.
$$
Both endpoints A,C are attained, and the maximum consecutive gap of this spectrum is at most G=max_i(delta_i), using the ordered partial sums, for example.

Here is a useful improvement of the previous intersection test.

**Lemma.** If C≥4A/3 and A≥3G, then the physical spectrum meets a forbidden band. There is no extra positive-margin requirement.

Proof: if A is forbidden, done. Otherwise let P be the least power of two at least A. Then A<2P/3<4A/3≤C. If C≤P, the attained endpoint C itself belongs to the band [2P/3,P]. Otherwise the entire band lies in [A,C]. It has width P/3≥A/3≥G, and contains an attained length by the maximum gap bound. This also shows the conclusion when the actual maximum gap is smaller than the chosen upper bound G. Endpoints are included throughout.

Choose compatibility at a length-L cell by the simple rule
$$
                    d\le D_L=\lfloor(3L-1)/7\rfloor.          \tag{1}
$$
Each transition then satisfies 3(1+L-d)≥4(1+d), giving C≥4A/3. This criterion specializes to the expanded Pass 734 thresholds on 5,9,10. On the new palette L=17,18,19,20,21 it gives respectively D=7,7,8,8,8, and maximum gap upper bound G=19.

## 2. Exact finite small-A screen, not a graph census

With (1), only overall minimum lengths A<3G remain for explicit checking. The following exact finite calculation is much smaller than enumeration by number of cells.

Fix a final A in this short range that is not itself forbidden. Enumerate multiplicities of the permitted (L,d) types with total base cost A (each copy costs 1+d). The reachable offset bitset starts with bit zero; a copy of type (L,d) changes the bitset S to S union (S shifted by L-2d). At every stage, discard a branch if any *present* offset j makes the **final** length A+j forbidden: further additions retain every present offset, since the zero choice is always allowed. This pruning is exact even for a partial multiset. Memoize the type index, remaining base cost, bitset, and number of copies capped at the required minimum number of cells. Offsets above floor(AG/2) cannot arise because each type's base cost is at least two. A branch ending at base cost zero with the requisite number of cells and no forbidden bit would be a genuine arithmetic countercontrol.

The [checker](check_pass_735.js) finds none in these three tests:

| Palette | Minimum cells | G | Recursive calls | Exhausted memo states |
|---|---:|---:|---:|---:|
| 5,9,10 (expanded Pass 734) | 2 | 8 | 244 | 205 |
| 17,18,19,20,21 | 3 | 19 | 4,985 | 4,716 |
| All eight lengths | 3 | 19 | 30,026 | 28,738 |

Thus in the new palette, and in fact across both palettes, every selection of actual intercell contacts that meets (1) at each pair **and excludes all parallel contacts** is a simple forest. Parallel exclusion is essential here: unlike the original pentagon argument, many genuine two-body contact arrangements survive the spectral bands.

The unbounded part uses the preceding endpoint lemma; the small-A cases are exact computer-assisted arithmetic and do not depend on any graph-size search.

## 3. A real accounting of exceptional parallel contacts

Use only the new palette 17 through 21 for the unrestricted-weight theorem. Form the simple conflict graph F on **actual** intercell edges of the Q cycle pack. Two contact edges conflict if:
1. at a common cell their distance exceeds D_L; or
2. they are parallel (the same two cell labels), even if both distances are compatible.

An independent set satisfies the forest conditions, so for k≥1 selected cells
$$
                             \alpha(F)\le k-1.                 \tag{2}
$$
The local distance conflicts at a length-L endpoint have degree cap c_L=L-1-2D_L, namely 2,3,2,3,4. We must also count parallel edges whose distances are compatible at both ends, since these have not already been counted by the distance conflicts.

This extra degree is sharply bounded by a small exact **physical port roster**. Fix an actual base contact between an L-cell and M-cell and rotate its two ports to (0,0). A second contact (x,y) must have nonzero x,y because Q is subcubic and each cell uses two Q edges at every port. With d the shorter distance from 0 to x in the L-cell and e similarly at M, its two-body cycle spectrum is
$$
 \{2+d+e,\ 2+L-d+e,\ 2+d+M-e,\ 2+L-d+M-e\}.
$$
All must be allowed. More than two parallel contacts can coexist only if their respective x and y coordinates are distinct and **every pair** satisfies the same necessary two-body test with the true pairwise distances. Exhausting candidate subsets under these necessary conditions gives upper bounds regardless of any other obstructions in the host. The following table reports the number of candidate ports relative to a fixed base edge, the maximum size of such a parallel set including the base edge, and the maximum number of extra parallel conflicts of that edge (the latter count requires both distances compatible). The last column is the resulting degree cap in F:

| L,M | Candidate pairs | Max multiplicity | Extra | Conflict degree cap |
|---|---:|---:|---:|---:|
| 17,17 |20|4|1|5|
| 17,18 |16|3|1|6|
| 17,19 |8|2|1|5|
| 17,20 |6|2|1|6|
| 17,21 |0|1|0|6|
| 18,18 |13|2|1|7|
| 18,19 |6|2|1|6|
| 18,20 |9|2|1|7|
| 18,21 |0|1|0|7|
| 19,19 |0|1|0|4|
| 19,20 |0|1|0|5|
| 19,21 |0|1|0|6|
| 20,20 |0|1|0|6|
| 20,21 |0|1|0|7|
| 21,21 |0|1|0|8|

The computation includes candidates that might fail other cycle constraints, which can only make the resulting upper bounds conservative. This proves that F has maximum degree at most eight, even counting all actual parallel edges.

## 4. A small but strict weighted independence bound

Set baseline numbers m_17=3, m_18=m_19=m_20=m_21=2 (the actual power-path justification comes in the next section). Give each length-L endpoint weight
$$
                     a_L=\frac{1001}{1000(L-m_L)}.
$$
An actual contact edge e joining lengths L,M has weight w(e)=a_L+a_M. We prove
$$
                    \alpha(F)\ge\sum_{e\in V(F)}w(e).          \tag{3}
$$
Consider greedy independent-set selection in a uniform random order of F's vertices. Every vertex earlier than all its neighbors is selected; this gives a simple probability lower bound of 1/(deg+1). For all unordered length pairs **except** 18,18, this bound using the table's cap is at least w(e) (exact rational checks included). For a contact of type 18,18 whose actual conflict degree is at most six, 1/7 also exceeds its weight, which is (1001/1000)/8. Only 18,18 contacts of degree seven need extra care. Call these tight vertices.

For a tight v, suppose there exists a neighbor z of v having a neighbor y outside the closed neighborhood N[v]. Let S=N[y] union N[v], using closed neighborhoods. Its size is at most 17 since deg(v)=7 and the full conflict degree is at most eight. The event that y,z,v are the first three in S in that order has probability at least 1/(17·16·15)=1/4080. On this event y is selected (none of its neighbors is earlier), z is rejected (y is an earlier selected neighbor), and v is selected (z is its only earlier neighbor, and y is not adjacent to v). The event is disjoint from the local-minimum event of v since z precedes v. Hence
$$
        \Pr(v\text{ selected})\ge1/8+1/4080>(1001/1000)/8.
$$

If a tight vertex v has no such y, its closed neighborhood N[v] is an entire connected component of F of order eight. We now show this component cannot be K8. All contacts of a clique are pairwise incident as underlying pairs of cell labels. Such a family either has a common label or involves exactly the three pairs on three distinct labels (because once two incident but different pairs a-b and a-c occur, a pair avoiding a must be b-c).

* In the common-label case the tight 18-to-18 contact conflicts with at most three at that common endpoint, and at most one parallel mate to the same other endpoint. It cannot have seven clique neighbors.
* In the three-label case two labels are the two 18-cells from v. If the third has length at least 18, the table bounds the three contact multiplicities by two each, too few for eight. If the third has length17, eight contacts would require exactly two 18-to-18 edges, plus three edges from each 18-cell to the 17-cell. For a clique, both 18-to-18 contacts must conflict with all three 18-to-17 contacts at each 18-cell. This conflict must arise at their common 18-cell by far distance, not by parallelism. But the two distinct 18-to-18 ports have distinct cyclic triples of far neighbors (distances 8,9,10 in either cyclic direction). Their far-neighbor sets cannot both contain the same three distinct ports. This is impossible.

So every such eight-vertex component has an independent set of size at least two. Its entire weight is at most 8·(1001/1000)·(2/14)<2. Remove each such component, select an independent pair within it, and apply the random-greedy argument to all remaining components. Every remaining tight vertex has the bonus event, and deletion of whole components does not change any remaining degree. Linearity of expectation, combined with the already paid components, proves (3). This is a self-contained strict improvement over the local-minimum probability bound in precisely the exceptional case where it would otherwise have no surplus.

It follows from (2) and (3) that
$$
                   \boxed{\sum_i a_{L_i}p_i\le k-1,}           \tag{4}
$$
where p_i counts all actual intercell ports used in cell i, including those in parallel groups and incompatible pairs. The selected forest is not assumed to contain every actual edge.

## 5. Boundary power paths for all five larger cell types

Each chosen induced cycle in Q of length L represents 3L physical vertices and has L canonical free ports, one in each member triangle. Any two distinct ports connected along a chosen Q cycle direction of d edges admit every physical path length in [2d+1,3d+2]. Appending one genuine exterior edge at each end gives [2d+3,3d+4]. The spectra for both cyclic directions are available; a same-label end would give a forbidden physical cycle directly.

Choose one real exterior edge at each canonical free port that has no contact inside U, except for at most one possible genuine bivalent defect. Let h_i count the chosen ports in cell i. Check the following exact property on a single L-cycle:
$$
 h_i>m_L \quad\Longrightarrow\quad
 \text{some two ports give an actual power-8, 16, or 32 path}.
$$
For 17-cells the bad shorter-distance set (no one of those three powers in either direction) is {1,8}; no four ports are pairwise bad. For 18-cells it is {1,3,9}; no three ports are pairwise bad. For 19,20,21 it is {1,3}; again no three ports are pairwise bad. These assertions are verified by exhausting all port subsets of the requisite sizes containing port zero (translation around the cycle loses no cases): respectively 560,136,153,171,190 sets. This includes all actual eligible lengths, not just adjacent-arc choices.

Assign one actual path through each qualifying cell to its corresponding power bank. The projected edges on the real exterior labels B=N_H(U)\U have pairwise disjoint physical interiors between cells. For each equal-power bank, repeated pairs would yield a forbidden cycle, and any dyadic cycle in the smaller projected graph would lift to a forbidden physical cycle. The bank is therefore simple and 2-degenerate by true order minimality, just as in Pass 732, and has at most 2b members, b=|B|. Across three banks we have q≤6b for the number q of qualifying cells.

Requiring the chosen Q cycles to be *induced* is important at these larger lengths: an internal chord could consume a canonical free port. Some of these lengths permit chords; they must not be silently counted as external ports.

## 6. Fixed growth without port restrictions

Suppose first that all t triangles of U are in the chosen pack. For k≥1 cells put u=|U|=3t. With at most d_0≤1 missing genuine port demand from a possible defect, (4) gives
$$
 \sum_i a_{L_i}h_i
 \ \ge\ \sum_i a_{L_i}L_i-k+1-a_{\max}d_0,
 \qquad a_{\max}=1001/14000.
$$
Every nonqualifying cell has h_i≤m_{L_i}; the maximum additional contribution of any qualifying cell above this baseline is exactly a_L(L-m_L)=1001/1000. Hence
$$
 (1001/1000)q\ge k/1000+1-a_{\max}d_0\ge k/1000.
$$
Since q≤6b and u≤63k, we conclude
$$
                     \boxed{378378b\ge u.}
$$
This theorem is entirely unrestricted as to the placements of actual intercell contacts, including far contacts and multiple physical connections to the same other cell. The factor is small because we exploit only the strict local probability surplus needed in the borderline 18-to-18 case.

There is a substantially sharper subpalette version. For a mixture containing only 19,20,21-cells, set a_L=(19/18)/(L-2). All six possible endpoint pairs have a_L+a_M≤1/(cap+1) directly from the table, so ordinary random greedy local-minimum probabilities suffice. Then q≥k/19 and q≤6b, with u≤63k, giving
$$
                       \boxed{7182b\ge u.}
$$
The earlier mixed 5/9/10 expansion constant 1/6720, and the more favorable 1/75 for homogeneous pentagon cells, remain valid under their respective premises.

For incomplete coverage, let s be the number of triangles contained in the selected large cells out of t triangles. At most 3(t-s) canonical ports connect to unselected triangles, each with weight at most a_max. The same calculation gives
$$
 6006b\ \ge\ k+1000-\frac{1001}{14}(3(t-s)+d_0).
$$
In particular a sufficiently complete mixed packing gives fixed relative growth even without exact coverage. If U is fully tiled but has total excess E of degrees above three in its induced graph, discard each designated cell containing a high internal vertex (at most 63E vertices), provided the retained designated cycles are induced. Applying the theorem to the clean retained region yields
$$
                  378378b\ge u-23837877E .
$$
Here 23837877=63·378379. If the retained region is empty, the inequality is automatic.

## 7. What remains

The local growth theorem now covers a whole additional allowed cycle-length band, rather than a single favored motif. It can be iterated over consecutive actual balls satisfying the tiling premise. It does **not** establish that every slow-growing ball admits an induced tiling by these or earlier cells. The lightweight compatible-forest screen also handles all eight lengths in a single mixed palette, but an unrestricted conflict-weight argument across the two palettes would require new control of mixed short/large-cell edges. The unrestricted fixed expansion rate, radius-seven floor, vertex ceiling and full conjecture remain open.

[Checker](check_pass_735.js) and [receipt](check_pass_735.txt) include the exact small-A screens, actual parallel contact geometry, rational weighted-selection tests, and 1,210 port-set checks. The unbounded-size arguments are written proofs; the finite arithmetic and geometric screens are exact computer-assisted controls, not an end-to-end Lean proof or a new general graph census.
