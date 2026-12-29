# Dyadic capture using only separation on the geodesic

29 December 2026 UTC. The [earlier metric estimate](GeodesicContacts.md#a-metric-estimate) pays for adjustment using many visits along the ordered coordinate. This version pays from the other, possibly nonmonotone coordinate alone. The price is a higher logarithmic exponent. No bound on the gaps of the ordered coordinate is assumed.

## Statement

Take real positions \(0\le y_1<\cdots<y_k<N\), \(N\) a power of two, with successive gaps at least one. Suppose the real numbers \(x_i\) are also pairwise separated by at least one, in arbitrary order, and satisfy
\[
                          |x_i-x_j|\le |y_i-y_j|+A,\qquad A\ge1.
\]
For each \(i<j\) put \(d_{ij}=y_j-y_i+|x_i-x_j|\). Fix \(K\ge 2\). Suppose that whenever \(|x_i-x_j|\ge KA\) there is no power of two of size at least four within \(|x_i-x_j|/K\) of \(d_{ij}\). Then, for \(k\ge2\),
\[
                  \boxed{\quad\log_2 N=O\left(\log_2(2A)+
                               \log_2^4(2KN/k)\right).\quad}      \tag{1}
\]

This assertion is about the metric. Its application to real tours must independently justify the indicated radius. The logarithmic loss is uniform in \(A,K,N,k\).

## Proof

Interpolate by \(x(y)=\min_i(x_i+|y-y_i|)\) on \([0,N]\), as in the earlier proof. It is 1-Lipschitz, with \(0\le x_i-x(y_i)\le A\). Write \(\rho=k/N\). Put
\[
 d=\lceil 20\log_2(2K/\rho)\rceil,\qquad M_0=2^{3d}.
\]
Divide each parent interval into \(M_0\) equal consecutive children. Use half-open cells for membership. Continue while child length is at least \(A\). We first show that sufficiently many levels give a parent with all of the following properties, using a sufficiently small absolute \(\eta>0\).

1. Its mark density is at least \(\rho/4\).
2. The conditional mark proportions \(p_j\) of the children satisfy \(\sum_j|p_j-1/M_0|\le\eta/d\).
3. With \(s_J=(x(\sup J)-x(\inf J))/|J|\), the mean of \((s_J-s_I)^2\) over the children \(J\) of this parent \(I\), **uniformly** over children, is at most \(\eta/d\).

### Choosing a parent

Pick a uniform mark and an independent uniform level out of \(J_*\) levels. Let \(I\) be its parent there. Denote the mean absolute discrepancy in item 2 (the sum displayed there) by \(D_I\), and let \(E_I=\sum_j p_j\ln(M_0p_j)\), with zero summands allowed. The expectations of these log-density increments telescope over levels along a random mark. Terminal density is at most one by integer cell lengths and spacing. Thus
\[
            \mathbb E E_I\le \ln(1/\rho)/J_*,
       \qquad \mathbb E D_I\le 2\sqrt{\ln(1/\rho)/J_*}.
\]
For the second inequality, \(-\ln z\ge 1-z\) with \(z=1/\sqrt{M_0p_j}\) yields \(E_I\ge \sum_j(\sqrt{p_j}-1/\sqrt{M_0})^2\). Apply Cauchy–Schwarz.

Write \(V_I\) for the uniform variance in item 3. Since the uniform mean slope equals \(s_I\) and \(|s_J|\le1\),
\[
            V_I\le\sum_j p_j s_J^2-s_I^2+D_I.
\]
Consequently \(\mathbb E V_I\le 1/J_*+\mathbb E D_I\), again by telescoping. At any level the probability of falling below the stated parent density is at most \(1/4\) by total length. Taking
\[
                    J_*\ge C d^2(1+\ln(1/\rho))
\]
for an absolute \(C\) sufficiently large depending on \(\eta\), the other two failures have total probability less than \(1/2\) by Markov's inequality. Hence such a parent exists.

### Translations inside a good parent

Translate its left endpoint to zero, and write its length as \(P\), child length \(t=P/M_0\). Both are powers of two and \(t\ge A\). Call a child bad if its slope differs from \(s_I\) by more than \(1/32\). The bad fraction is at most \(1024\eta/d\). The empty fraction is at most \(\eta/d\).

For each \(a=1,\ldots,d\), put \(h=P/2^a\). Consider the child pairs differing in bit \(a\) from the most significant end of their \(3d\)-bit indices. The earlier child has left endpoint \(u\), the later \(u+h\). For the earlier child, except for \(O(\eta M_0/d)\) choices at this scale, all the following hold.

* It is occupied and good.
* At most a fraction \(1/32\) of the children in \([u,u+h)\) are bad. To count exceptions, each bad child occurs in at most \(h/t\) such windows.
* The child of a point \(v\in[u+h/2,u+h]\) satisfying
\[
                         v-u+|x(v)-x(u)|=h
\]
is occupied. Choose one solution by continuity before imposing this last condition.

For the last count, let \(\sigma\in\{-1,1\}\) attain the maximum for \(g_\sigma(y)=y+\sigma x(y)\), so \(g_\sigma(v)-g_\sigma(u)=h\). The growth of \(g_\sigma\) along the source child is at least \(t/5\). Indeed for \(|s_I|\le3/4\) either sign works by goodness. Otherwise
\[
       |x(v)-x(u)-s_I(v-u)|\le(v-u)/32+2h/32+4t < (v-u)/2
\]
by the window condition and \(h/t\ge2^{2d}\). The attaining sign agrees with \(s_I\). As in the earlier estimate, a given target child receives at most eleven sources per sign. The \(g_\sigma(u)\)'s of those sources are in an interval of width \(2t\) and increase by at least \(t/5\). This proves the count for unoccupied targets too.

For every surviving pair of children we must have
\[
                         |x(u+h)-x(u)|\le 100 K t.              \tag{2}
\]
Indeed \(u+h-v=|x(v)-x(u)|\), so by the Lipschitz property a failure of (2) gives \(|x(v)-x(u)|>50Kt\). Choose one mark in the source child and one in the child of \(v\). Their actual \(x\)-difference is greater than \(50Kt-2t-2A>KA\), whereas the actual \(d_{ij}\) differs from the power \(h\) by at most \(4t+2A\). This violates the assumed exclusion. The important translation in (2) is the **unshifted** one, by exactly \(h\).

### A connected set of translated bins

Use the \(d\) most significant bits as coordinates of a binary cube, separately for each fixed choice of the low \(2d\) bits. Over all these cubes at most \(O(\eta M_0)\) edges were lost. For sufficiently small fixed \(\eta\) one cube loses fewer than \(2^d/20\) edges. Its surviving graph has a connected component on at least \(9\cdot 2^d/10\) sites.

Here is an elementary justification. In the full binary \(d\)-cube, from each vertex to each other vertex follow the path changing the differing bits in coordinate order. Each undirected edge is used by at most \(2^d\) ordered pairs, by specifying the source bits before the changed bit, the target bits after it, and the orientation. Thus fewer than \(2^{2d}/20\) pairs could be separated after the deletions. If all components had size at most \(9\cdot 2^d/10\), the number of still-connected ordered pairs would be at most \(9\cdot 2^{2d}/10\).

By (2) all the values of \(x\) at the chosen child left endpoints in this component lie in an interval of width at most \(100Kt\,2^d\). Include now **all** children with the same high bits as any of these. This enlarges the \(x\)-range by at most \(2P/2^d\), by the Lipschitz property. For the actual marks allow a further \(2A\). These children contain at least \(4/5\) of the marks in the parent by item 2. Yet the interval of width
\[
             100 K P/2^{2d}+2P/2^d+2A
\]
holds at most that width plus one many actual \(x_i\)'s, by spacing. This is less than \(\rho P/10\) by the choice of \(d\) and \(P\ge2^{3d}A\), contradicting item 1.

There is therefore no such parent. Since one level costs \(3d\) bits of length and the next terminal child would be shorter than \(A\), the displayed threshold for \(J_*\) gives (1).

## Scope

A monotone second coordinate was nowhere assumed. The price near each target must be available on the **same** pair chosen in its test. In particular the proof does not draw independent coordinate values from disjoint tests, nor does it compress a branch of a tree to a private arm without checking intersections.

[Finite checks](check_contact_translations.py) verify the translation count and sampled cube components separately. [Receipt](check_contact_translations.txt). The logarithmic thresholds are justified by the written estimate.
