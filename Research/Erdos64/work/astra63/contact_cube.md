# Two logarithms for dyadic capture from geodesic separation

29 December 2026 UTC. A refinement of [ContactTranslations.md](ContactTranslations.md). The exponent reduction uses a dense subgraph of a cube. A giant connected component is unnecessary. No individual upper bound on the ordered gaps enters the estimate.

Use the exact metric hypotheses of that note. Thus
\[
 0\le y_1<\cdots<y_k<N,\qquad k\ge2,\qquad
 |x_i-x_j|\le |y_i-y_j|+A
\]
with \(A\ge1\), \(N\) dyadic, and the \(y\)'s and the \(x\)'s each pairwise separated by at least one. Order on \(x\) is arbitrary. Let \(K\ge2\). Whenever \(|x_i-x_j|\ge KA\), suppose the real
\[
 |y_j-y_i|+|x_j-x_i|
\]
has no power of two at least four within \(|x_i-x_j|/K\). Then
\[
             \log_2 N=O\left(\log_2(2A)+\log_2^2(2KN/k)\right).
\]
A physical application has to justify the exclusion radius and endpoint errors on the actual pair being used.

## Coarse bins in a good parent

Write \(\rho=k/N,\ d=\lceil 30\log_2(2K/\rho)\rceil,\ M=2^{3d}\). In particular \(d\ge60\). Use the same interpolation \(x(y)=\min_i(x_i+|y-y_i|)\) and subdivide each parent interval into \(M\) equal half-open children as long as the new length is at least \(A\).

Take sufficiently small absolute \(\eta>0\). By the entropy and slope telescoping in [the parent choice](ContactTranslations.md#choosing-a-parent), after \(J\ge C(1+\log(1/\rho))\) levels, some parent \(I\) has density at least \(\rho/4\), conditional child proportions \(p_i\) satisfying
\[
                   \sum_i |p_i-1/M|\le\eta ,
\]
and uniform variance of child slopes at most \(\eta\). Indeed the mean discrepancy at a uniform mark and a uniform level is at most \(2\sqrt{\ln(1/\rho)/J}\), and the mean slope variance is at most this plus \(1/J\). Markov and the at-most-one-quarter probability of low density give the assertion. The threshold here is constant in \(d\).

Translate the left endpoint of this parent to zero. Write \(P=|I|\), \(t=P/M\) and \(L=P/2^d\). Make a coarse bin from all children with the same high \(d\) bits in their index. Thus every coarse bin has length \(L\) and contains \(2^{2d}\) children.

At each of the \(d\) shifts \(s=P/2^a\), \(1\le a\le d\), pair children whose indices differ in bit \(a\). As in [the translation proof](ContactTranslations.md#translations-inside-a-good-parent), all but \(O(\eta M)\) pairs at each shift obey
\[
                  |x(u+s)-x(u)|\le100Kt                            \tag{1}
\]
for the earlier child left endpoint \(u\). Only one shift at a time is needed. All but \(O(\eta M)\) sources are occupied, have slope within \(1/32\) of the parent slope and have at most a fraction \(1/32\) of children with worse slope in \([u,u+s)\). The window count holds by summing the bad-child counts over starts.

Choose \(v\) with \(v-u+|x(v)-x(u)|=s\). Thus \(u+s/2\le v\le u+s<P\). For an attaining sign \(\sigma\) the nondecreasing function \(y+\sigma x(y)\) gains at least \(t/5\) on the source. Either sign suffices when the parent slope has absolute value at most \(3/4\). Otherwise the attaining sign agrees with that slope since the error over \([u,v]\) is at most \((v-u)/32+2s/32+4t<(v-u)/2\). At most eleven such sources per sign can map to a given child containing \(v\), since their starting values in that function are separated by \(t/5\) and lie in an interval of length \(2t\). Thus only \(O(\eta M)\) more sources can have an empty target. A failure of (1) would imply \(|x(v)-x(u)|>50Kt\). Actual marks in the two children would then have \(x\)-gap above \(KA\) and distance within \(4t+2A\) of \(s\), violating the hypothesis.

## Dense cube and a Hamming ball

On the \(d\)-cube of coarse bins keep a cube edge if (1) holds for **any** common choice of the \(2d\) low bits. At most \(O(\eta d\,2^d)\) edges are lost. Also delete vertices whose mark mass is below half the mean among bins. There are at most \(2\eta\,2^d\) of these, by the child discrepancy bound. For small enough \(\eta\), at least \(0.4d\,2^d\) cube edges remain. Peeling vertices of degree below \(h=\lfloor d/3\rfloor\) leaves a nonempty subgraph of minimum degree at least \(h\). Every retained coarse bin has at least \(\rho L/8\) marks.

From any vertex in that subgraph explore paths along which Hamming distance from the start increases by one at each step. Each reached vertex in layer \(i<h\) has at least \(h-i\) neighbors in layer \(i+1\), and each such neighbor has at most \(i+1\) predecessors. Thus at least \(\binom hi\) vertices are reached in layer \(i\). In particular \(2^h\) bins are reachable within \(h\) steps.

Along each used edge the interpolated values at the left ends of the coarse bins differ by at most \(2L+100Kt\le3L\). All marks in the reached bins therefore have actual \(x\)-coordinates in an interval of length at most \(6hL+2L+2A\). By spacing this implies
\[
                      2^h \rho L/8\le (6h+5)L ,
\]
which is impossible for the stated choice of \(d\). Indeed \(\rho\ge4\cdot2^{-d/30}\) and \(h\ge d/3-1\).

Thus the count of levels is \(O(1+\log(1/\rho))\), and each uses \(3d\) bits. This proves the stated bound. Only the metric estimate has been improved. In particular independent physical turns and a usable passage radius remain necessary inputs.
