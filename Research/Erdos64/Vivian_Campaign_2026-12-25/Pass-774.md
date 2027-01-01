# Pass 774 — Anisotropic parallel-contact charge and a saturated hierarchy countercontrol

1 January 2027 UTC. **Open.** [Pass 773](Pass-773.md) obtained expansion across an increasing but bounded-ratio mixed-scale window. To extend toward completely disparate scales, we need an estimate which does not automatically charge the full size of the larger cell for every parallel contact. Here is an exact two-body geometric restriction and a genuinely anisotropic multiplicity bound. We also exhibit an explicit abstract hierarchy showing why the largest-band cycle bill alone cannot prove expansion, even if every intercell contact is simple. Both results help identify where a real physical argument is still necessary.

## 1. Two clusters of large-cell ports

Retain the actual induced triangle-cell model of Passes 769–773. The simple subcubic triangle contact graph Q has no cycle lengths in \([2D/3,D]\) for all dyadic D. Two cells have allowed lengths \(P<L<4P/3\), \(Q_0<M<4Q_0/3\) with dyadic \(Q_0\ge8P\), \(P\ge32\). We write \(Q_0\) for the large dyadic base, not for the graph. Let \(\Delta=M-Q_0\).

Retain compatible ports as before inside some one cyclic interval of length \(D_L+1\) or \(D_M+1\), where \(D_L=\lfloor(3L-1)/7\rfloor\). The shorter cyclic port distances of any two retained parallel contacts are actual ordinary coordinate differences d,e in the two retained intervals, with
\[
                         d<4P/7,\qquad e<4Q_0/7 .
\]
The actual two-cell cycle spectrum includes
\[
                    A=2+d+e,\qquad C=2+d+M-e.
\]
These cycles use the short arc of the small cell, and respectively the short or long arc of the large cell; no other contacts are used.

Since \(Q_0\ge8P\) and \(Q_0\ge256\), we have
\[
                     Q_0/2<C<2Q_0 .
\]
Indeed \(M-e>4M/7>Q_0/2\), while \(C<4Q_0/3+4P/7+2<2Q_0\). To be allowed, C must therefore either be less than \(2Q_0/3\) or greater than \(Q_0\). In the second case
\[
               e<\Delta+d+2<\Delta+4P/7+2=:S_0 .
\]
In the first case \(e>M-2Q_0/3+d+2\), so \(A>Q_0/3\). Also
\[
                       A<2+9Q_0/14<2Q_0/3 .
\]
Avoidance of the smaller forbidden band \([Q_0/3,Q_0/2]\) implies \(A>Q_0/2\), hence
\[
                e>Q_0/2-d-2>Q_0/2-4P/7-2=:F_0 .
\]
Thus every retained parallel pair obeys the explicit near/far alternative
\[
                       \boxed{e<S_0\quad\text{or}\quad e>F_0.}     \tag{1}
\]
These intervals are disjoint: using \(\Delta<Q_0/3\) gives
\(F_0-S_0>Q_0/6-8P/7-4\ge Q_0/42-4>0\).

Unwrap the actual selected interval of the larger cell, with retained port coordinates y. Take its least retained coordinate \(y_0\). By (1) every retained coordinate is either in the near cluster \(y-y_0<S_0\), or in the far cluster \(y-y_0>F_0\). The first cluster has diameter at most S0. The latter, if nonempty, has diameter at most
\[
 D_M-F_0\le -Q_0/14+3\Delta/7+4P/7+2\le3\Delta/7+2\le S_0 .
\]
Thus all its retained ports split into **at most two coordinate clusters, each of diameter at most \(\Delta+4P/7+2\)**. There is no dependence on the full large-cell scale other than its excess \(\Delta\) above its band base.

## 2. An anisotropic multiplicity estimate

Within either cluster order the parallel contacts by their small-cell x coordinates. They are all distinct, as are the y coordinates. In any increasing or decreasing subsequence of the y coordinates, the sequence \(z_i=x_i+y_i\) or \(x_i-y_i\) has pair differences exactly d+e. Thus its differences plus two are genuine short-short two-cell cycle lengths in Q; it is an admissible line set of [Pass 772](Pass-772.md). Its diameter plus two is at most
\[
                        W=\Delta+8P/7+4
\]
because its two coordinate spans are respectively at most \(4P/7\) and \(S_0\).

By the Pass 772 line theorem every such subsequence has size at most \((6/5)W^{21/50}\). Apply the increasing/decreasing subsequence product bound separately to the two clusters. The total retained parallel multiplicity satisfies
\[
            \boxed{m\le (72/25)\,(\Delta+8P/7+4)^{21/25}.}    \tag{2}
\]
This improves the isotropic \(O(Q_0^{21/25})\) bound whenever the large-cell excess \(\Delta\) is small compared with its huge dyadic base. It also combines with the trivial cap m≤L and the earlier isotropic bound by taking the minimum.

For example if \(\Delta\le P\) and \(P\ge64\), then \(W\le9P/4\), giving \(m<7P^{21/25}\), independent of how enormous \(Q_0/P\) is. If the two dyadic bases instead differ by less than eight, the isotropic bound of Pass 772 gives \(m\le(42/25)(4P)^{21/25}<7P^{21/25}\) as well. Thus there is a uniform *smaller-band* sublinear parallel bound for the additive near-bottom palette \(P_i<L_i\le P_i+P_{\min}\), with any range of band bases. Also if \(Q_0\ge16P\) and \(\Delta\le P\), the far cluster is empty by the displayed diameter inequality; then the factor two in (2) can be dropped.

This is only a parallel multiplicity estimate. Unlike Passes 770–773, it does not by itself control the number of higher bands to which a smaller cell can send its contacts.

## 3. Why the largest-scale cycle bill alone cannot yield expansion

The previous Pass 773 bound said every compatible simple quotient cycle has sum of cell lengths \(<14P_*/3\), where \(P_*\) is its largest dyadic band base. This is necessary but insufficient to force unsaturated cell ports for entirely unrestricted mixed scales. The following explicit abstract countercontrol illustrates the gap. It deliberately concerns a graph on **cell labels with assigned allowed sizes**, not a claimed physical dyadic-free triangle-inflated graph.

Take dyadic \(P_0\ge32\), \(L_0=5P_0/4\), \(m=L_0\). At levels \(1\le j\le m\) set \(P_j=8^jP_0,\ L_j=8^jL_0\), all inside their corresponding allowed bands. Take \(N=L_m\) low cells (each assigned size L0). For each level j, partition the N low cells into equal blocks of size \(L_j\), using nested partitions as j increases. Introduce a level-j high cell for each block, of assigned size \(L_j\), and join that high label by one contact edge to every low label in its block. There are no other edges.

Every low label has degree exactly m=L0 (one contact per level). Every high label at level j has degree exactly \(L_j\). Thus the simple bipartite label graph is fully saturated: every vertex has degree equal to its assigned port capacity. No parallel contacts were used.

For any simple cycle, let j be the largest high level on it. The cycle lies inside one j-block, since deleting higher levels separates the different j-blocks. It contains exactly one high label at level j. Removing that label leaves a path in one of its (j−1)-blocks. Such a path contains at most one (j−1)-label; removing that label splits into at most two paths in lower blocks. Iterating, the number of level-i high labels for \(1\le i<j\) is at most \(2^{j-1-i}\), and the number of low labels at most \(2^{j-1}\). (For j=1 there is no cycle.) Consequently the sum of assigned cell sizes along the cycle is at most
\[
 L_j+\sum_{i=1}^{j-1}2^{j-1-i}L_i+2^{j-1}L_0
       <\tfrac76 L_j=\tfrac{35}{24}P_j
       <\tfrac{14}{3}P_j .
\]
Thus every simple cycle satisfies even a much stronger version of the largest-band cycle-length budget, while all cells have every abstract port occupied. No conclusion of boundary growth can follow merely from port capacities, simplicity and that budget. A physical implementation would still have to assign the actual cyclic ports and avoid every forbidden length in its independent arc spectra; no such implementation has been asserted or found. In particular this is **not** a counterexample to triangle-inflated Erdős–Gyárfás.

This countercontrol explains why the broad mixed-band result must still exploit relative port distances or multiply visiting the same large physical cell. A promising next obstruction is to study the multiple short returns made by lower-level blocks to a common huge cell. If they form intersecting or ordered port pairs, the short-short and medium-arc spectra, not just the abstract contracted cycles, may force a forbidden length. Equation (2) provides an exact scale-sensitive price for such contacts when the large cell is near its band base.

## 4. Checks and scope

[Controls](check_pass_774.js), [receipt](check_pass_774.txt): 50,000 exact two-body spectrum tests across large scale gaps, 2,000 compatible port-set checks of the near/far cluster theorem, and exact symbolic nested-hierarchy weight checks. These validate arithmetic of the analytic proofs, not the existence of a dyadic-free realization of the hierarchy.

No new unrestricted radius floor or universal fixed-block multiplication theorem. The remaining proof must convert scale-separated contacts into physical forbidden cycles or actual boundary mass. Native Dot compute only; no user Codex.
