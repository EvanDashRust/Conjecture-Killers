# Nearly quadratic decay of the missing cycle directions

1 January 2027 UTC. The [minimum connected support](minimum_support.md) improves the [earlier moment bound](basis_moment.md) for the actual rank deficit. It avoids any unevaluated power exponent in the conclusion. The absolute multiplicative constant still depends on the signed distance proof.

## 1. The rank bound

Let G be connected, simple, dyadic-free, with order n at most the ordinary minimum, including the case of an infinite comparison. Let z count sites of degree below three. Thus \(n\le2N\) also holds. For integer \(L\ge3\) let \(\tau_L\) be the codimension of the span of simple cycles of length at most L within its binary cycle space. Then
\[
               \boxed{\displaystyle
      \tau_L\ll n\frac{\ln^3(2L)}{L^2}
                         + z\frac{\ln(2L)}{L}
                         + z(n/L^9)^{1/6} {\bf1}_{n>L^9}.}     \tag{1}
\]
In particular at either actual minimum or at \(z\le1\) the right side can be replaced by \(C n\ln^3(2L)/L^2\). At \(z=1\) use \(\tau_L=0\) for \(L\ge n\), and \(z(n/L^9)^{1/6}\le n/L^9\) for \(n>L^9\).

**Proof.** Write \(k=\tau_L\) and suppose \(k>0\). If \(k>n\), first remove enough output coordinates of the quotient to get a surjection of dimension n. In that case apply the calculation below with \(k'=n\); otherwise set \(k'=k\). Either map annihilates every short cycle. The [minimizer](minimum_support.md) has rank \(k'\) and its cycle space maps injectively. In particular it has girth greater than L. Delete bridges and then isolates to get F, of rank \(k'\) and order
\[
                     v\ll z+\sqrt{n k'\ln(2+n/k')}.
\]
Indeed each vertex retained has at least two incidences still present.

Apply [the localized girth calculation](basis_moment.md#3-localizing-the-girth-estimate) to F inside G, at \(s=L^9\). Each induced site set in G has at most twice its order in edges by the ordinary comparison. For \(s<n\) use [the finite partition](expander_partition.md#1-partition-statement) with z initial marks. For \(s\ge n\) no cut is needed. Hence
\[
        k'\ll v\ln(2L)/L + nL^{-3}\ln(2L)
                               + z(n/L^9)^{1/6}{\bf1}_{n>L^9}.
\]
If \(k'<n/L^2\) the target follows directly. Otherwise \(\ln(2+n/k')=O(\ln(2L))\). Either the terms outside the square root pay at least half of \(k'\), or
\(k'\ll\sqrt{nk'}\ln^{3/2}(2L)/L\), giving the desired bound by squaring. Finally \(k\le 2n\) by the edge count, so \(k\le2k'\). This proves (1).

## 2. A second logarithmic choice and a basis estimate

In fact the last term in (1) can be dispensed with at a cost of changing the z term. One may always use the full F without a partition, obtaining
\[
       \tau_L\ll n\frac{\ln^3(2n)}{L^2}
                            +z\frac{\ln(2n)}{L} .
\]
For this variant take the girth estimate directly with \(\ln(2n)\). This weaker logarithm can be preferable in a damaged subgraph. The two estimates are simultaneous.

For any minimum total length simple-cycle basis \(\mathcal B\) at an actual minimum, with \(1\le q<2\), (1) gives
\[
 \begin{split}
 \sum_{C\in\mathcal B,\ |C|>L}|C|^q
                   &\ll_q n L^{q-2}\ln^3(2L),\\
 \sum_{C\in\mathcal B}|C|^q&\ll_q n,\qquad
                \max_{C\in\mathcal B}|C|
                   \ll \sqrt{n\ln(2n)} .                       \tag{2}
 \end{split}
\]
The first two estimates sum the rank tails at \(2^j L\) by [the greedy argument](basis_moment.md#4-from-rank-to-a-basis-and-actual-labels). For the last, if \(\tau_L>0\), take any nonzero binary linear functional vanishing on the short span. The one-coordinate case of [the support theorem](minimum_support.md#5-other-uses-of-the-minimization) gives a cycle outside the short span of length \(O(\sqrt{n\ln(2n)})\), so L is below that bound. This argument gives just one logarithm under the radical. It says nothing about the length of a **longest** physical cycle outside a shortest basis.

For \(k_v\) distinct short-cycle edge classes at site v the same local linear algebra yields
\[
                   \sum_v(k_v-1)
               \ll n\ln^3(2L)/L+{\bf1}_{G\text{ has a cutvertex}} .
                                                                    \tag{3}
\]
This controls all the shared names on every scale simultaneously. A common contact of high degree can have many incidences in a single class, a distinct quantity.

## 3. Gap at a fixed cutoff

At the two edge-minimized order minima,
\[
     n/D_L-1\le g_L\le \tau_L\le C n\ln^3(2L)/L^2 .
\]
Use [the effective lower calculation](radial_rank_cutoff.md). A fixed L with \(C D_L\ln^3(2L)<L^2\) would suffice. A sufficient asymptotic target is \(D_L=o(L^2/\ln^3 L)\) even on a subsequence. No such growth estimate follows merely from its computability. [The stronger estimate](expander_basis_moment.md) uses disjoint paths in the original block to raise the power beyond two. [The version with arbitrary deletions](robust_rank.md) allows losses at a sparse set of actual vertices.
