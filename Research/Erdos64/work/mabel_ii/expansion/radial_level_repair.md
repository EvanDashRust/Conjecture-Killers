# Restoring the connections of a seed after deletion on few levels

2 January 2027 UTC. A metric alternative to [adding physical edges after vertex deletion](radial_repair.md). Here we preserve connectivity, without an upper bound on the length of the detour. We pay only for the number of **different distance levels of deleted sites**. The activated parities are on the original graph before any sites are deleted.

## 1. Arbitrary deletion, with levels at an arbitrary connected set

Let X be simple and dyadic-free, 2-connected, of order \(n\le2N\), with z sites of degree below three. Use the [quotient estimate](quotient_iteration.md#1-a-single-step) at an available exponent \(Q>2\) with its strict numerical comparison inputs. In particular under [the difference-count transfer](price_difference_seed.md#3-iteration-consequence) we can use **any fixed \(2<Q<3\)**. Put \(p=Q-1\), \(L=\ln(2n)\). We use the global-log representative bound
\[
     m_{\rm cyclic}\le C\big(1+z+n^{1/Q}h^{1-1/Q}L^E\big)       \tag{1}
\]
for joint rank h at a fixed E. The argument also works with the earlier \(Q=2\) input.

Fix a nonempty connected vertex set A. Write \(B_j(A)\) for the closed j-neighborhood using distances in the **original** X. Let S be any vertex set. Suppose two sites of \(A-S\) can be joined in \(X-S\) but are disconnected in \(X[B_d(A)-S]\). Put
\[
            k=\#\{j:0\le j\le d,\ S\text{ meets level }j
                                         \text{ from }A\}.
\]
Then
\[
           \boxed{\displaystyle
             d\ll 1+z+n^{1/Q}(1+k)^{1-1/Q}L^E .}                \tag{2}
\]
In particular, for all S at at most k different levels, the whole connectivity relation of \(X-S\) on \(A-S\) is preserved inside the same neighborhood of A at sufficiently large coefficient in (2). Several paths certifying this relation need not be disjoint. Only the **radius in X** is bounded, and no order restriction on an auxiliary graph at radius d is being used.

## 2. An expensive physical parity in each clear radial interval

Let \(f(v)=d_X(v,A)\). Take a maximal interval of consecutive levels \([a,b]\subseteq[0,d]\) containing no deleted site, with \(l=b-a\ge1\). Fix the surviving connection in \(X-S\) that fails in the restricted graph. On a simple path for it, record the successive visits to \(B_a(A)\). Each such visit lies in \(B_d(A)-S\). At least one pair of consecutive visits changes the component of \(X[B_d(A)-S]\). These two visits must be joined by an excursion leaving \(B_a(A)\), since a surviving edge would keep them in the same component.

Let U be the component of \(X-B_a(A)\) containing the open part of this excursion. All its actual outside neighbors lie at level a and hence survive. Color those labels by their component in \(X[B_d(A)-S]\), and partition the colors into two sides separating the observed pair. Every proper U passage across these sides must reach level above b. Indeed otherwise all its ordinary sites have level in \([a+1,b]\) and survive, giving a connection within \(B_d(A)-S\) between the two different colors. This test concerns **all** passages of the original U, even if they visit deleted vertices at larger levels.

Take the parity of the edges from the first color side into U. This is nonzero on the original cycle space. Close one proper crossing by a path in \(X[B_a(A)]\), which is connected because A is connected. This closing may go through deleted sites, as the parity test is on X. The result is one real cycle since the open parts are disjoint. Every simple cycle odd on the indicated edges makes some proper crossing in U between labels of different sides. This follows by splitting at successive visits to the exterior. Traversals returning to the same label contribute even parity. Such a cycle pays at least l edges with both ends in the levels \([a,b]\), by following the crossing until level b is reached.

This argument is a use of [the local incidence test](radial_rank_cover.md#2-cut-packing-inside-the-genuine-regions) on the **radial part of the cost only**. The open components U for different intervals can be nested.

## 3. Summation and inversion

There are at most \(k+1\) nonempty clear intervals. Summing b minus a over them, including zeros, gives at least \(d-2k\). Choose one minimum representative for the **joint** projection above, at rank at most \(k+1\). Each nonzero test has an odd simple cycle within this representative by surjectivity and decomposition of a preimage. Even when the same physical cycle answers several of the tests, the paid sets of edges are disjoint because their endpoint levels are in disjoint intervals. Thus
\[
             d-2k\le m_{\rm cyclic}.
\]
If all intervals have length zero, use \(d\le2k\) directly. Since \(k\le n\), (1) proves (2). No lower estimate on the number of independent coordinates was necessary.

A sharper necessary condition at a failed radius, when \(d\ge C_0(1+z)\), is
\[
             1+k\gtrsim_Q
               (d^Q/n)^{1/(Q-1)}L^{-EQ/(Q-1)} .                     \tag{3}
\]
This forces actual losses spread over distinct levels whenever the right side is large. More generally if one process gives several cuts \(S_j\) at different stages, the same bound applies to their union using just the occupied levels, provided the indicated connection still survives in the full graph with that union deleted.

For several starting sets \(A_i\) and individual failures as above at radii \(d_i\), assume the \(B_{d_i}(A_i)\) are pairwise disjoint. Then
\[
                 \sum_i d_i
                    \ll 1+z+n^{1/Q}
                          \left(\sum_i(1+k_i)\right)^{1-1/Q}L^E .       \tag{4}
\]
Indeed the previous shell payments are disjoint across all the balls. Each failure requires the existence of all levels through \(d_i\), so the total \(1+k_i\) is \(O(n)\). Alternatively (4) with a multiplicative factor t holds when any edge belongs to at most t of the paying balls, since the sum of actual local payments then charges any representative edge at most t times. In the latter version when the number of empty one-site levels to absorb exceeds n, use \(\sum_i d_i\le O(tn)\) from the required radial paths inside the balls. The deleted sets need not agree between the different tests.

## 4. Compact 2-connected enlargements

At one deletion, (2) gives the following statement. Every connected A of order at least three lies in a single actual induced 2-connected block inside
\[
                 X[B_R(A)],\qquad R=O(1+z+n^{1/Q}L^E).
\]
Indeed every pair of sites of A still present after any one deletion is connected there, by 2-connectivity of X and (2). A connected A meeting two different blocks in edges would have a cutvertex separating two surviving A sites, impossible. A single bridge cannot carry A. Inducing on the resulting block preserves its 2-connectivity. For a two-site A one may first add an adjacent third site. Thus [the order-saving enlargement](radial_envelope.md) has a radius counterpart with no degree premise. These two bounds are not asserted for the same enlarging subgraph.

At multiple deletions there is a direct consequence for terminals. Suppose \(Y\subseteq A\) has size h and, whenever at most \(h/(10C)\) sites of X are deleted, one surviving component contains at least \(h-C|S|\) members of Y. For any \(1\le k\le h/(10C)\) take
\[
                      R_k=C'\big(1+z+n^{1/Q}(1+k)^{1-1/Q}L^E\big)
\]
rounded up, at sufficiently large \(C'\). In the induced graph on \(B_{R_k}(A)\), after **any** deletion of at most k sites the terminal majority still has the same lower count. The reason is that all its connections among the surviving Y sites are preserved by (2). This is also true after a larger deletion that occupies at most k levels and for which the original terminal retention still holds.

In particular the treewidth plus one of this induced graph is greater than k. Otherwise a centroid bag balancing Y would leave at most half of Y per component. Using [the compact terminal projection](radial_mass_profile.md#4-projecting-retained-terminals-to-an-actual-compact-level), one can use for A a ball of radius \(O_b(z\ln(2n)+n^b)\) at any fixed \(b>1/3\), around a vertex of the chosen projected part. The retention coefficient then changes to that of the projected list. The resulting lower bound is on a genuine neighborhood, without an appeal to a clique completion. No bound on the volume of that neighborhood or its loss of physical stars has yet been derived from this radius estimate.

More locally, for any radial growth function the alternative is
\[
 \boxed{\displaystyle
      k<1+\operatorname{tw}(X[B_{R_k}(A)])
       \quad\Longrightarrow\quad
      k\ll 1+z+|\partial_X B_{R_k}(A)|+|B_{R_k}(A)|^{1/(2+\eta)} .}
\]
Here use the [width-versus-loss estimate](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) with its **additional terminal-majority hypotheses** on the closure by the exterior neighbors. Its low count is at most z plus their number. The monotonicity of treewidth under inclusion transfers the lower bound, and the exterior contribution to volume is absorbed by its linear cost. This last inequality is conditional on those width inputs and does not by itself eliminate the large-volume case.

[Finite controls](radial_level_check.py) and [receipt](radial_level_check.txt) check 116 failures of connectivity in smaller balls, 60 disjoint clear-interval parities and 69 odd witness payments. Run `python -B radial_level_check.py` with NetworkX. The checks exercise the graph argument independently of the quotient exponent.
