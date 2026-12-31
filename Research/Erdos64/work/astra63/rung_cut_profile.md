# A linear rung theorem under a logarithmic lower bound on cuts

31 December 2026 UTC. Finite continuation of [almost linear rungs](almost_linear_rungs.md). The cycles can merge along arbitrary disjoint paths through previously discarded sites. A dual estimate for simultaneous isolating cuts replaces expansion at the order of the full graph by a condition at every smaller scale. The original lengths of the rungs play no role.

## 1. Statement

Use two linear orders on the n names of the rungs between P and Q, \(n\ge2\). Make the multigraph Z on the names by joining consecutive names in each order, keeping an edge twice when appropriate. For a set U put \(b(U)=\min(|U|,n-|U|)\), and count edges of its cut with multiplicity.

**Theorem.** Fix \(\eta,\xi>0\). If every nontrivial cut of Z satisfies
\[
                 |\partial_E U|\ge
                      \xi\big(\log_2(2 b(U))\big)^{3+\eta},      \tag{1}
\]
some simple path between the ends of P uses at least \(c_{\eta,\xi}n\) rungs. The constant is positive and computable. The same result holds under (1) on any subfamily of the rungs, with its own count and orders. Indeed the obtained path expands using the genuine rail segments. In particular every fixed lower bound \(\xi' b(U)^\alpha\) with \(\alpha>0\) suffices for a linear conclusion. No degree comparison in a dyadic-free graph occurs.

The proof also describes a necessary concentration of small cuts in a potential failure sequence. It improves the range of the [DFS expansion test](rung_dfs.md#2-a-consequence-on-the-two-original-orders) when large sets are allowed expansion tending to zero.

## 2. Disjoint connectors and isolating cuts

Work in the graph X on two copies of the n names. Each copy is its ordered path, the P path closed by one additional formal edge. There is one rung between corresponding sites. Thus the maximum degree is three, allowing the formal parallel edge for \(n=2\). The actual subdivision of a rung is suppressed only within this calculation.

Let disjoint simple circuits be given, some distinguished as small. Assume there are at least two circuits. For each small circuit i let \(\lambda_i\) be the minimum edge cut size separating its whole vertex set from all the other circuits together in X. There are at least
\[
                          \frac14\sum_{i\ {\rm small}}\lambda_i \tag{2}
\]
mutually vertex-disjoint links between **different** circuits, with at least one small end, meeting all circuits only at their ends.

To prove this, contract each small circuit to a separate terminal and all the other circuits together to one more terminal, the latter omitted if empty. Remove loops, keeping all parallel edges. Pack paths between different terminals with unit edge capacities fractionally. The finite linear-program dual assigns nonnegative lengths to the edges making each terminal-to-terminal path have length at least one. One can take paths avoiding all intermediate terminals in the program: any path between distinct terminals contains one of these. At each small terminal integrate the size of the cut of its metric ball from radius zero to \(1/2\). These cuts separate that terminal and so their integral is at least \(\lambda_i/2\). The sum of all integrals is at most the total assigned edge length: realize each edge as an interval of its assigned length, and the portion charged at one terminal is at most the length of the part of the interval within its open half-ball. Those half-balls are disjoint. Zero-length edges can be contracted for this bound or handled by assigning zero contribution. Finite linear-program duality therefore gives fractional value at least half the sum.

Independently color each terminal with one of two fair colors. At least half the fractional weight goes between colors for some coloring. By the ordinary integral edge version of Menger's theorem there are at least this many edge-disjoint paths between the two terminal sets. Trim each to consecutive terminal visits of different colors. Undo contraction at their ends. These paths cannot share interior sites since a shared site would require at least four incidences. Nor can they share a physical terminal contact, since each vertex on an old circuit has at most one incidence not in it. A path touching the terminal representing all large circuits stops there, so no hidden passage through different uncontracted sets is used. This proves (2).

## 3. Promotion with these links

Use the promotion calculation of [§4](almost_linear_rungs.md#4-one-promotion-stage) with two changes. First, after the initial packing with N rungs, permanently mark those rungs. Whenever a marked rung is removed, retire its mark even if some later link traverses it again. Sizes are counts of still marked rungs. A link may include other rungs and may be arbitrarily long. Only its end contacts on the present circuits enter the search. Second, allow the starting threshold h to be any sufficiently large fixed integer and take
\[
  H_j=h(3/2)^j,\qquad \epsilon_j=\theta (j+1)^{-1-\eta/4},
\]
where \(0<\theta\le1/100\) is fixed sufficiently small that \(2\sum_j\epsilon_j<1/10\). Enlarge h so \(\epsilon_j H_j\ge2\) at every stage. Integer or rational smaller parameters suffice, for example one may decrease \(\eta\) to a smaller positive rational throughout. The random initial argument there gives \(N\ge a_h n\) unless a linear P-end path was already found.

Partition each circuit into bins using the cyclic order of the marked rungs, keeping both ends of each marked rung together. Include every actual site between successive marked rungs in the preceding rung's part. The separation rule of the earlier proof still gives at most \(\lfloor\epsilon_j H_j\rfloor\) lost marks for a deleted bin arc and at least \(2H_j-1\) surviving marks between separated deletions on the same old circuit. All the disjoint links of (2) can be used as possible edges between bins. Their interiors avoid **every** current circuit. If there are more than
\[
                      2000 N/(\epsilon_j^2 H_j)
\]
such links, the same random bin selection, cycle on distinct bins, deletion and installation promotes all participating small circuits. Every output cycle includes at least two remaining old sections. There are no compatibility requirements involving other links, as the whole family was simultaneously disjoint. The loss in marks at a stage is at most \(2\epsilon_j N\). As before the number of small circuits strictly decreases at each successful operation.

If at any time just one circuit remains with at least \(N/2\) marks, it already gives the required linear path by the same formal-edge test. Otherwise at a halt of the search, with at least two active circuits, (2) gives
\[
                  \sum_{i\ {\rm small}}\lambda_i
                         \le 8000N/(\epsilon_j^2 H_j).          \tag{3}
\]

## 4. Summing the small-circuit losses

Every isolating cut of a small circuit in X has at least \(\xi(\log_2(2H_j))^{3+\eta}/5\) edges. To see this, let U consist of names with **both** copies on its own side. It contains the names of the marked rungs used by that circuit and excludes those marked on any other circuit, so \(b(U)\ge H_j\). Each name split by the cut charges a different crossing rung. All edges of \(\partial_E U\) either cross the physical cut on a rail or touch a split name, giving at most five times the cut size. This proves the assertion from (1).

Consequently at the halt the total number of marks on the remaining small circuits is bounded by
\[
       L_j\le \frac{60000N}{\xi\epsilon_j^2
                                      (\log_2(2H_j))^{3+\eta}}.
\]
Choose h so large before the initial sampling that these bounds sum to less than \(N/10\). Indeed after division by N the summands are bounded by a constant times \((1+j)^{-1-\eta/2}\), and for fixed j tend to zero as h increases. The tail can be bounded explicitly by an integral and the finite initial part tested directly. Delete all remaining small circuits at that stage, continuing with the larger ones.

These removals and the promotion losses keep more than \(N/2\) marks throughout. We thus stop at a single sufficiently large circuit before the increasing size requirement exceeds N. The prescribed-end result follows. In this use of expansion there is **no deletion-dependent rate** required on a surviving subgraph. All isolations are in X itself, even though the current marking may be sparse there.

## 5. A necessary family of sparse cuts

Even without (1), at the halt the small circuits can be put in **disjoint** isolating shores with their own optimal boundary sizes \(\lambda_i\). Take a smallest optimal shore at each small terminal. For two different ones the difference sets are still permissible isolating shores. The sum of their two cut sizes is at most the former sum by undirected cut posimodularity (partition the vertices into the intersection, both differences and the exterior). Minimality forces the intersection empty.

Here is one consequence. If the prescribed-end maximum is \(o(n)\) along some sequence, fix \(\eta>0\), a starting threshold h and the tolerance schedule of §3. For every sufficiently large index the initial linear alternative fails, so \(N\ge a_h n\). All marks must eventually be lost. Some stage j with at least two active circuits therefore has
\[
                    L_j\ge c_\eta N/(j+1)^{1+\eta/2}.
\]
Indeed promotion costs under \(N/10\), and encountering only one circuit prior to the last removal costs at most twice the maximum P-end path count, which is \(o(N)\). Choose \(c_\eta\) small enough by convergence of the series.

At this stage (3) gives a subfamily carrying at least half that mass with each
\[
                      \lambda_i\le C_\eta (j+1)^{3+\eta}.
\]
Indeed there are at least \(L_j/(1.5H_j)\) small circuits and each costs at most \(1.5H_j\) marks in the discard. Each of their disjoint shores contains at least \(H_j\) full names and misses at least \(H_j\) full names. The boundary of the corresponding set of full names in Z is at most \(5\lambda_i\). The argument works for arbitrarily large fixed h. It gives no assurance of a prescribed relation of j to the original n.

All charges in this note are for actual paths or numerical cut inequalities. No universal linear rung bound is inferred at this point.
