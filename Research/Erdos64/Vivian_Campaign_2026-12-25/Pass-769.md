# Pass 769 — Uniform growth for large triangle cells across any common dyadic band

1 January 2027 UTC. **Open.** The earlier dense-cell expansion proofs, [Passes 734–736](Pass-736.md), covered triangle contact cycles of lengths 5,9,10,17 through 21. Here we prove a general analytic extension to **every later allowable cycle-length band, with no upper bound on the cell length**, when intercell contacts are simple, and a precise quantitative loss for extra parallel contacts. This gives an explicit size-independent positive one-step expansion factor on a new unlimited structural class, rather than another larger finite type screen.

## 1. Physical model

Let H be a genuine order-minimum dyadic-free graph in the full or one-defect class (secondary edge minimization allowed). Let U be an actual induced region partitioned into vertex-disjoint triangles, with maximum induced physical degree at most three. Its triangle contact graph Q is simple and subcubic: a twofold contact between the same triangles would give a literal square, and each triangle vertex has at most one contact outside its triangle. A cycle of d contacts in Q realizes all physical lengths in \([2d,3d]\) by choosing the one- or two-edge arc through each triangle. Consequently Q has no cycle length in any band \([2D/3,D]\) for powers D.

Assume Q has a complete tiling by disjoint induced cycles (cells) of lengths \(L_i\) in one common later band
\[
                  P<L_i<4P/3,\qquad P=2^j\ge32.
\]
The lengths may vary throughout the band, with no requirement of equal cell size, and the analysis is uniform over P. A cell contributes \(3L_i\) physical vertices to U. Each triangle on a cell cycle uses two of its three physical ports on the internal cell cycle. The one remaining free port at each Q vertex is its canonical possible intercell or exterior contact. As the cell cycles are induced and cover Q, all Q contacts not on these cycles are actual intercell contacts. Let k be the number of cells, \(e\) the actual number of intercell contacts (counting parallel contacts separately), and \(p_i\) the total number of these at cell i. Thus
\[
                       u=|U|=3\sum_i L_i,\qquad \sum_i p_i=2e .
\]

## 2. Same-band compatible contact graph: triangles may survive, longer cycles cannot

Set \(D_L=\lfloor(3L-1)/7\rfloor\). An actual pair of cell ports is compatible if the shorter cyclic distance d is at most \(D_L\). Consider any selected simple set of intercell contacts, meaning at most one chosen contact for each pair of cell labels, with every pair meeting at a cell compatible.

Suppose the selected simple contact graph contains a cycle through k'≥4 distinct cells. The actual Q graph then realizes the lengths
\[
 A+\sum_{i\in I}\delta_i,\quad A=\sum_i(1+d_i),\quad
 C=\sum_i(1+L_i-d_i),\quad \delta_i=L_i-2d_i,
\]
by making independent actual arc choices inside those distinct cells. The endpoints A,C are attained and the maximum successive gap is at most \(G=\max\delta_i\). Compatibility gives \(C\ge4A/3\) term by term.

The elementary spectral observation of Pass 735 applies: if \(A\ge3G\), the spectrum meets a forbidden band. Otherwise
\[
              A<3G<4P.
\]
If A itself is forbidden, done. If C≥8P/3, then A<8P/3 (else A already forbidden). If \(C\le4P\), the attained endpoint C is forbidden; if \(C>4P\), the entire band \([8P/3,4P]\) lies between A and C, and its width \(4P/3>G\) forces a spectral point there. Thus any such escaping cycle would necessarily have \(C<8P/3\).

But if k'≥5, since \(1+L_i-d_i>4P/7\), we have \(C>20P/7>8P/3\). If k'=4 and \(C<8P/3\), then
\[
 A=\sum_i(L_i+2)-C>4P-C>4P/3,\qquad
 A\le3C/4<2P.
\]
This puts the attained A in the forbidden band \([4P/3,2P]\). Contradiction.

**Therefore every compatible simple intercell contact graph has no cycle of length four or greater.** Its only possible cycles are triangles. These cannot share edges (two triangles sharing an edge yield a square), and deleting one edge of each triangle gives a forest. If the graph has k vertices and e' edges, its triangles number at most e'/3, so \(e'-e'/3\le k-1\). In particular
\[
                          e'\le \tfrac32(k-1).               \tag{1}
\]
This is weaker than the early small-palette forest theorem but holds for *every* later same-band palette without a finite small-A screen.

**Real triangle countercontrol.** One cannot assume (1) improves to a forest for arbitrary large bands. At P=1024 take the three actual cell lengths and shorter port distances
\[
                  (L,d)=(1330,100),(1090,466),(1090,466).
\]
They satisfy all distance restrictions. Their entire three-cell cycle spectrum is \(\{1035,1193,1351,2165,2323,2481\}\), all outside the forbidden bands. Construct a Q graph consisting of those three actual induced cycles joined by one intercell edge on each pair, at the displayed port distances. Every Q cycle is either one original cell cycle or one of those six total lengths, because each cell has just two intercell edges. Triangle inflation therefore gives a genuine local dyadic-free physical support. Its unused ports have low degree, so it is **not** a counterexample to Erdős #64; it is a countercontrol to unrestricted extension of the earlier compatible forest lemma. Our proof allows exactly this sort of triangle.

## 3. Quantitative contact bill including the parallel exception

Let \(e_{\rm extra}\) count the contacts beyond one on each distinct unordered pair of cell labels. Fix one actual representative contact per such pair; there are \(e-e_{\rm extra}\) of them. Independently in every cell choose a uniformly translated cyclic interval of \(D_L+1\) ports. Retain a representative contact only if the ports at both ends are chosen. At a cell any two retained ports are compatible. The selected graph is simple, so (1) applies.

Since \(D_L+1=\lceil3L/7\rceil\), each port is retained with probability at least 3/7, and a contact between distinct cells with probability at least 9/49. Taking expectations in (1),
\[
                e-e_{\rm extra}\le(49/6)(k-1),
 \qquad \sum_i p_i \le (49/3)(k-1)+2e_{\rm extra}.          \tag{2}
\]
No bound on the degree of a label outside U and no uniform port spacing are used. The only remaining unpriced intercell feature is the exact excess multiplicity \(e_{\rm extra}\); it is carried explicitly to the result.

## 4. Many disjoint power-8 boundary paths, rather than one per giant cell

At each canonical free port with no intercell contact, choose one actual outside incidence, if present. Since all but at most one genuine defect have full degree in H, the number \(h_i\) of ports chosen in cell i satisfies \(h_i\ge L_i-p_i-d_i\), where \(\sum d_i\le1\). This is a count of distinct actual physical port vertices, not an assumption on the distinct exterior labels.

On the cyclic index set of a cell, form the graph of distance-two pairs of chosen free ports. The full distance-two graph on \(L_i\) indices has independence number at most \(L_i/2\): for odd L it is one cycle, for even L it is two cycles of length L/2. The induced graph of chosen ports therefore has at least \((h_i-L_i/2)_+\) edges, since selecting one endpoint from every edge and deleting it leaves an independent set.

Each such distance-two edge spans a three-triangle cell arc. Its two chosen outside incidences, the two intertriangle contacts, and the three triangle passage choices realize all path lengths \([7,10]\), including a genuine length-eight path between the actual exterior labels. The chosen labels differ, as equal labels would already give a physical 8-cycle.

Select a maximal family of **vertex-disjoint three-triangle arcs** among these distance-two choices in a cell. Each selected arc meets at most five arcs including itself, since an arc is indexed by its clockwise starting triangle, and overlapping arcs start at cyclic offset at most two. Hence the selected number is at least \((h_i-L_i/2)_+/5\). Distinct selected arcs in different cells are automatically disjoint. Every chosen power-8 path has private actual open interior off the outside boundary S. Equal-price projection on S is simple (a duplicate would give a literal 16-cycle) and has no dyadic cycle (lift the genuine private paths). At the true order minimum it has at most \(2|S|\) edges, since it is a strictly smaller dyadic-free graph and therefore 2-degenerate.

Consequently, setting \(b=|S|\), we have
\[
\begin{aligned}
10b &\ge \sum_i(h_i-L_i/2)_+\\
    &\ge \tfrac12\sum_i L_i-\tfrac{49}{3}(k-1)-2e_{\rm extra}-1 .
\end{aligned}
\]
Let \(L_{\min}=\min_i L_i\ge33\). Since \(k\le \sum_i L_i/L_{\min}\), it follows that
\[
 \boxed{
 b\ge\frac{1}{30}\left(\frac12-\frac{49}{3L_{\min}}\right)u
                        -\frac{e_{\rm extra}}5 .
 }                                                               \tag{3}
\]
We discarded the positive constant \((49/3-1)/10\); the inequality also covers the one genuine defect. For all \(L_{\min}\ge33\), the coefficient in parentheses is at least \(1/198\), giving the size-independent statement
\[
                         \boxed{b\ge u/5940-e_{\rm extra}/5.}      \tag{4}
\]

In particular **if the intercell contact graph is simple**, every such large-cell region, at *any* allowed common dyadic band from P=32 upward and with unrestricted actual port distances, has
\[
                            |N_H[U]|\ge(1+1/5940)|U|.
\]
For modest parallel excess, \(e_{\rm extra}\le u/2376\), the weaker fixed expansion \(1+1/11880\) still holds. Thus a large same-band cell region can avoid this expansion only by maintaining linearly many additional parallel contacts. The bound is uniform in the cell size because many boundary pairs in a giant cell are selected with *disjoint* physical interiors, rather than counting only one ticket for the entire giant cell.

If such a tiling covers only a subset V of a ball U and the rest of U has t vertices, the boundary of V is contained in the exterior of U together with those t sites. The same estimate gives \(b_U+t\ge |V|/5940-e_{\rm extra}/5\) for the actual induced tiled subset. This provides a quantitative large-cell alternative for mixtures with a small untiled remainder. Freely mixed widely separated dyadic bands and high parallel multiplicities are not settled by this argument.

## 5. Reproduction and status

[Finite control](check_pass_769.js), [receipt](check_pass_769.txt): 32,000 same-band spectral comparisons on cycles with four or more cells (29,204 in the formerly difficult short-A branch), the explicit genuine three-cell control, and 6,720 actual distance-two port-set/arc-packing checks. The proof of no compatible cycle with at least four cells and the weighted boundary inequality are written analytic arguments, not inferences from that finite range.

This is a fixed-factor expansion theorem on a newly unlimited dense structural class. It does not establish that all slowly growing balls must be partitioned into these cells, nor an unrestricted radius floor or absolute vertex ceiling. Parallel-contact and mixed-band obstructions are now explicitly identified. Native Dot only.
