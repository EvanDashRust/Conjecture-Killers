# A separate cycle in the top quarter below a power

31 December 2026 UTC. Written strengthening of the valuation argument in [rounded slack](dyadic_slack_rank.md). There is no order assumption. All ranks refer to the actual ordinary binary cycle space.

## 1. Finite inequality and strict endpoint

Let G be a nonempty finite simple dyadic-free graph with cycle rank r and
\[
                           M=\sum_v\lfloor d(v)/2\rfloor .
\]
When \(r>0\), let \(\tau\) be the maximum of \(j/D(j)\) over simple cycle lengths j in G, with \(D(j)\) the least power of two at least j. Then
\[
                         2\tau\ \ge\ 1+r/M.                     \tag{1}
\]
Consequently **every connected such graph of minimum degree at least two with at most two bivalents contains a cycle of length**
\[
                              3D/4<j<D                            \tag{2}
\]
for some D a power of two. The strictness with two bivalents will use a single edge.

For each cycle C of length j put \(a(C)=2j-D(j)\). In the binary polynomial ring with \(u=1+t\), consider
\[
                            P=\sum_F t^{\sum_{C\in F}a(C)}
\]
over all edge-disjoint simple-cycle families. Every nonempty family's exponent is positive and even. Thus \(P(0)=1\), and
\[
                         \deg P\le (2-1/\tau) M .                \tag{3}
\]
At the edge expansion of [the deletion identity](dyadic_slack_rank.md#2-the-deletion-identity) use principal price \(t^2\) on each edge. A correction at C has value \(t^{a(C)}u^{D(j)}\). In the residual graph after deleting the edges of a chosen correction family W the even-support polynomial has order at least \(2r(G-W)\) at one, since an edge test costs two orders. Thus the contribution of W to P has order at least
\[
       \sum_{C\in W} D(|C|)+2r(G-W)
          \ \ge\ \frac{\sum_{C\in W}|C|+r(G-W)}{\tau}
          \ \ge\ r/\tau.                                        \tag{4}
\]
The full edge count is allowed as the rank loss. We used \(\tau>1/2\) for the residual term. Combining (3) and (4) gives (1).

In the degree class of the assertion, \(2r\ge M+2-b\) where b counts bivalents. Absence of (2) forces \(b=2,\ \tau=3/4,\ 2r=M\). In this equality case the degree and vanishing order of P must both equal \(a=4r/3\). In particular a is an even integer. Every family contributing to its highest term uses capacity M, hence uses both incident edges of every bivalent.

Fix one such edge e, and restrict P to the families using e, obtaining \(P_e\). The top coefficient is unchanged. In the deletion expansion with \(e\notin W\), take the residual even sets containing e. Their polynomial has order at least \(2(r(G-W)-1)\) at one since the one forced coordinate costs at most one rank. If \(e\in W\) no residual restriction is needed. The odd partition count in the deletion identity is unchanged, since the restriction is a property of the union of the cycles. Therefore the restricted version of (4) is at least \((r-1)/\tau=a-4/3\) in all cases. This still holds at residual rank zero by the zero polynomial for a required edge in a forest. As all exponents are even the order at one must be even, hence at least a. The nonzero polynomial of degree a is then exactly \(u^a\). But \(P_e(0)=0\), a contradiction.

## 2. Defect bound at all degrees

If no cycle has length in (2), (1) gives \(2r\le M\), also valid when r is zero. This holds on every subgraph. With z sites below degree three it implies \(\sum_v(d(v)-4)_+\le4z\) by the same degree calculation as [third window §3](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere). Truncate to maximum degree four, losing at most \(4z\) edges and creating at most that many further low sites. No nonempty set off those low sites with at least three sites outside can be behind two vertices, by restoring the contacts and pruning leaves as there. Indeed this would violate (2) in the at-most-two-bivalent class. Thus the bounded-degree three-neighbor theorem in that proof applies and gives
\[
                               |G|\le C z
\]
with C absolute and unevaluated. The absence of a nonempty graph with \(z=0\) follows already from (1).

By [the bounded-length theorem](absolute_window_edges.md#6-generalization-to-edge-labels-and-other-cycle-tests) applied to (2), the same estimate holds for some absolute bounded length cutoff in that test. In particular a bounded cutoff and an edge-disjoint packing of positive linear size hold when the low count is negligible. The strict endpoint in §1 is separate from these asymptotic dependencies.

## 3. The two ranges together, without length caps

In the connected minimum-degree-two class of §1, a nonbridge block with at most two bivalents exists. If there is a cut vertex take an end block with at most one bivalent away from its joint. A bridge cannot be an end block by minimum degree two. In the block one has both a cycle in (2) and a cycle satisfying
\[
                                  D/2<j<2D/3
\]
for a possibly different power D by [the earlier finite result](third_window.md#1-finite-theorem). These are separate simple cycles in the same physical block.

There must also be a theta, three internally disjoint paths between two vertices, in which two of the cycles belong to different sides of the ratio \(2/3\). Indeed every two edges of the block lie on a common cycle by 2-connectivity. Using a cycle through one edge of each of the two just found gives a pair on different sides sharing an edge. For two cycles sharing a fixed edge e, regard them without e as simple paths between its ends. Replace one subpath at a time by a subpath of the target, extending the common initial section up to the first later return to the old path. The replacement avoids that old path internally, and the prefix already in common cannot be revisited. Each two successive cycles thus form a theta retaining e, and at a change of side that theta has the claimed property. This argument does not require the upper member in the theta itself to exceed \(3D/4\).

[Independent finite controls](check_upper_window.py) and [receipt](check_upper_window.txt) test family scores, polynomial orders, the restricted edge polynomials and rounding. They do not certify the asymptotic inputs.
