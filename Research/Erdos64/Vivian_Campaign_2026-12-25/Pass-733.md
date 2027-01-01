# Pass 733 — mixed dense-cell expansion and the near-antipodal escape

1 January 2027 UTC. **Erdős #64 remains OPEN.** We extend Pass 732's forest mechanism from homogeneous 15-site cells to a mixed family of 15-, 27- and 30-site cells. This obtains a genuine (conditional on explicit structural coverage) fixed radial multiplier of **1+1/240**, without imposing a low internal density or bounding the original degree of exterior vertices. We also identify precisely why the straightforward removal of the short-port condition fails, and a quantitative restriction on long cycles in the remaining contact graph.

## 1. Setup and physically realizable cycle spectra

Keep Pass 732's setting: H is an order-minimum dyadic-free graph, secondarily edge-minimized, in the ordinary or one-defect class. Let U be an induced region completely partitioned into t vertex-disjoint actual triangles with induced maximum degree at most three. Its simple triangle contact graph Q has maximum degree at most three, and every Q cycle of integer length d yields every actual H length in [2d,3d]. Consequently Q contains no cycle with length in any band
$$
                [2P/3,P],\qquad P=2,4,8,16,\ldots.
$$
All statements about lengths refer to actual simple cycles. The gaps between these real forbidden bands have endpoint ratio 4/3.

Select disjoint Q cycles of lengths L in {5,9,10}. Each is induced: any chord, in a cycle of one of these orders, produces at least one cycle of forbidden length (3,4,6,7 or 8). Every Q vertex in such a cell has at most one edge leading outside its designated cycle. In particular two distinct intercell edges incident to the same cell have different Q endpoints.

For a pair of intercell contact endpoints in a cell of length L, let d denote their shorter cyclic distance. Impose the following **short-port condition** on the selected cell-to-cell contact edges:

* for L=5, no further condition (d≤2 automatically);
* for L=9 or L=10, every pair of intercell contacts at that cell has d≤3.

The condition concerns only contacts between selected cells, not edges to unselected triangles or the real exterior of U. There is no assumption that all arbitrary 9- or 10-cycles have short ports.

Suppose the cell contact multigraph contains a cycle through k distinct cells, treating two parallel contacts as a cycle with k=2. The two contact vertices in each cell are distinct, so internal traversals have lengths d_i or L_i-d_i, independently. Using the k actual connecting edges gives genuine simple Q cycles of all lengths
$$
 A+\sum_{i\in I}\delta_i,\quad
 A=\sum_i(1+d_i),\quad
 \delta_i=L_i-2d_i,\quad
 C=A+\sum_i\delta_i=\sum_i(1+L_i-d_i).
$$
The range endpoints A,C are attained. Consecutive attainable lengths have gap at most max(delta_i), since even the sequence formed by adding the increments one at a time covers the range with at most this gap. All these cycles are simple because the distinct visited cell bodies are disjoint and all chosen internal paths are simple.

## 2. Mixed short-port contact forest

The allowed transition types are
$$
 (5,1),(5,2),(9,1),(9,2),(9,3),(10,1),(10,2),(10,3).
$$
Their respective contributions to C-4A/3 are
$$
 7/3,\quad0,\quad19/3,\quad4,\quad5/3,\quad22/3,\quad5,\quad8/3.
$$
Thus C≥4A/3, every increment is at most eight, and all types except (5,2) contribute at least 5/3 of surplus. The special type (5,2) has unit increment.

If at least seven transitions are special, their unit increments supply the complete interval of offsets [0,m] for m≥7. Adding any further increment δ≤8 leaves no integer gap between the old interval and its translate; induction shows that every integer from A to C is attainable. Since the ratio C/A≥4/3, this range necessarily contains an integer in a forbidden band: if A is not forbidden, let P be the smallest power of two ≥A. Then P<2A and A<2P/3<4A/3≤C. In fact ceil(2P/3)≤C and lies in the forbidden band because P is integral.

If k≥12 and fewer than seven transitions are special, at least six transitions each contribute surplus≥5/3. Therefore C≥4A/3+10 and A≥24. If A itself is forbidden we have finished. Otherwise the same P satisfies A<2P/3<4A/3. The intersection of [A,C] with [2P/3,P] has length at least eight, because the forbidden band has width P/3≥A/3≥8 and C-2P/3>10. As the attainable spectrum has maximum gap at most eight, this intersection must contain an attainable length. Contradiction.

The remaining k=2,...,11 are an exact finite **transition-spectrum calculation**, not graph enumeration. For each k we enumerate the nonnegative multiplicities of the eight types whose sum is k. Given each multiset, compute all possible offsets by the recurrence S←S union (S+δ), starting with S={0}, and check whether one A+s lies in a forbidden band. Multisets suffice since the possible lengths depend only on the types, not the order of traversal. The accompanying integer bitset checker exhausts respectively
$$
36,120,330,792,1716,3432,6435,11440,19448,31824
$$
multisets, totaling 75,573; every one has a forbidden length. This includes k=2, so parallel edges are excluded as well. Consequently
$$
 \boxed{\text{The mixed short-port cell contact multigraph is a simple forest.}}
$$
The unbounded part of the argument is analytic. The finite case is reproducible exactly by the included small dependency-free code; it is explicitly computer-assisted, not externally Lean-certified.

## 3. Boundary power paths of the actual mixed cells

A selected length-L Q cell has 3L actual H vertices, and L canonical free ports (one in each triangle, not used by the two cycle connections). For two free ports separated by a chosen direction of d Q edges, every physical path length in [2d+1,3d+2] is attained, as in Pass 732.

A free port without a contact to another triangle of U has an actual outside neighbor in B=N_H(U)\U, except for at most one possible degree-two defect. Choose just one exterior edge per such port. Thus high-degree labels in B do not artificially inflate the count. Let h_i count these selected exterior ports of cell i.

* A 5-cell with h_i≥2 has an actual internal path of length 6 or 14 between two selected ports: use direction d=2 for nonadjacent ports, or d=4 for adjacent ports.
* A 9-cell with h_i≥3 has a pair of nonadjacent ports. Their shorter distance is 2,3 or4. For distance 2 use d=2 to attain 6; for distance 3 use the other direction d=6 to attain 14; for distance 4 use d=4 to attain 14.
* A 10-cell with h_i≥3 has two ports with the same parity around the even cycle. Their shorter distance is 2 or4, yielding 6 or14 by the same interval rule.

Appending the two selected exterior edges makes an actual power-8 or power-16 path. Assign every such qualifying cell to one of the two banks, selecting one path per cell. Let q_L be the number of qualifying L-cells, k_L their total counts, and q=q_5+q_9+q_10. Interiors of different cells are disjoint. A same-label path would close a forbidden cycle; two same-power paths with the same unordered endpoint pair would also make a forbidden cycle. The equal-power projection argument of Pass 732 gives at most 2b paths in each bank, where b=|B|: any dyadic cycle in the projected simple graph lifts to a forbidden physical cycle, and a smaller graph with minimum degree≥3 would contradict order minimality. Equivalently each projection is 2-degenerate and has at most 2b edges. Hence q≤4b, separately accounting for both powers.

Let k=k_5+k_9+k_10 and s=5k_5+9k_9+10k_10. The forest permits at most 2(k-1) free ports used for mutual selected-cell contacts. The remaining t-s triangle vertices in Q have total degree≤3(t-s), so consume at most that many selected-cell ports. With d_0≤1 for a possible genuine defect, for k≥1,
$$
 h_B=\sum_i h_i\ge s-2(k-1)-3(t-s)-d_0=4s-2k-3t+2-d_0.
$$
On the other side,
$$
 h_B\le k_5+2(k_9+k_10)+4q_5+7q_9+8q_{10}
      \le k_5+2(k_9+k_10)+32b.
$$
Thus the partial-packing theorem is
$$
 \boxed{32b\ge4s-3t-3k_5-4k_9-4k_{10}+2-d_0.}
$$
Since 3k_5+4k_9+4k_10≤3s/5, writing theta=s/t and u=3t gives
$$
 b\ge \frac{17\theta-15}{480}u+\frac{2-d_0}{32}.
$$
A negative right side is merely uninformative. In particular theta>15/17 uniformly bounded away from that threshold gives a fixed relative growth factor. Complete mixed short-port coverage (s=t) gives
$$
 32b\ge2k_5+5k_9+6k_{10}+2-d_0\ge(2/5)t,
 \qquad\boxed{|N_H[U]|\ge(1+1/240)|U|.}
$$
Pass 732's sharper 1/75 is retained for homogeneous pentagon coverage. The mixed result makes the dense-cell class broader, not its existing best constant worse. A complete mixed tiling with small internal excess E can be handled by deleting every cell containing a vertex of internal degree≥4, provided the designated original intercell contacts satisfy the short-port condition on retained clean cells. The deleted order is at most 30E; applying the theorem to the clean retained union yields
$$
 \boxed{240b\ge u-7230E}.
$$
For E≤u/14460 this gives b≥u/480. The empty retained case is trivial. As before, on balls the actual boundary size is precisely the next distance layer, so these results are real one-step radial multipliers whenever their premises hold.

## 4. Why arbitrary contact distances cannot be ignored

There is an actual small countercontrol to the unconditional forest statement with mixed cells. Take a 5-cycle and a disjoint 10-cycle in Q; join them by two edges at distinct endpoints. The selected contact distances are respectively 2 and 5. The only simple cross-cell cycle lengths are 9 and 10, calculated as 2+{2,3}+5. The internal cycles have lengths 5 and 10. All are allowed by the triangle-quotient bands. Thus the multigraph on the two cycle bodies contains a parallel-edge cycle yet Q satisfies the band restrictions.

This also has a physical realization: replace each Q vertex by a triangle and attach its at most three incident Q edges to distinct triangle vertices. Each simple physical cycle either stays in one triangle or projects to a simple Q cycle (two separate visits to a triangle would require four distinct contact vertices, impossible). Accordingly its nontriangle lengths are in [2d,3d] with d in {5,9,10}, and none are powers of two. This is a genuine dyadic-free induced-region witness, **not** a minimum-degree-three counterexample to Erdős #64: unused triangle ports remain bivalent. Do not drop the short-port restriction on the basis of the earlier pentagon result.

## 5. Near-antipodal transitions as the remaining bill

A general long-cycle necessary condition does survive without the short-port condition. Let the actual port-simple cells along a quotient cycle have arbitrary lengths≤L, and retain the same A,C spectrum. Every consecutive gap is at most L (indeed at most L-2). If A≥3L and C≥4A/3+L, then either A is already forbidden or the next forbidden band has width≥L, starts before 4A/3, and intersects [A,C] in length≥L. The exact spectrum must hit it. In a band-free quotient, therefore,
$$
  A\ge3L\quad\Longrightarrow\quad
  \sum_i d_i>\frac{3\sum_i L_i-k-3L}{7}.
$$
In a long homogeneous cell cycle this forces the average contact distance towards the antipodal end. A concrete corollary for cycles consisting solely of 9- or 10-cells: let r count the number of transitions with d_i≥4. For k≥16, we have A≥2k≥30 and
$$
 A\le4k+2r,\qquad C\ge7k-2r,\qquad
 C-4A/3\ge(5k-14r)/3.
$$
If r≤k/4, this difference is at least k/2≥8. Here the actual maximum increment is eight and A≥24, which suffice by the same band intersection argument with L replaced by the gap bound eight. Thus every surviving quotient cycle of k≥16 solely through 9/10-cells has **strictly more than a quarter of its transitions at distance at least four**. This is an orientation-sensitive obstruction rather than treating all contractions as free unweighted edges.

The next target is to force short transitions often enough from minimum degree and boundary geometry, or charge these compulsory long separations across multiple real cycles. The actual countercontrol above makes it necessary to use more than the band arithmetic alone. The global fixed multiplier remains open, as do radius≥7, the five p5 patterns, and unrestricted vertex/circumference ceilings.

[Deterministic checker](check_pass_733.js) and [receipt](check_pass_733.txt): 75,573 small transition multisets, induced-cycle chords, port-pair/triple layouts, full port-count inequalities and the explicit unrestricted countercontrol. These are executable finite controls together with written general arguments, not a graph census or an end-to-end Lean proof.
