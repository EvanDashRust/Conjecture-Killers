# Connected two-cut layers of bounded mean order

The [connected-layer argument](connected_two_cuts.md) also has a version with no **maximum** layer size. This finite bound is useful where some individual chains may be arbitrarily long.

Keep the same nested edge-disjoint cuts, connected layers \(W_i\) and cubic dyadic-free host H. Write \(n_i=|W_i|\) and assume
\[
                          \sum_{i=1}^h n_i\le C h
\]
for a fixed integer \(C\ge2\). There is an explicit \(H_*(C)\) such that either \(h\le H_*(C)\) or some connected two-edge shore K in a layer, of order at most \(128C\), supplies the [three-copy construction](pocket_amplification.md#the-strict-cubic-decrease) of a strictly smaller simple bridgeless cubic counterexample. It suffices to test \(A_K+A_K\) just on those short rungs. This statement is independent of one-defect comparisons.

## Many active layers at bounded cost

A layer is active if its two-track totals admit a step one or two. Otherwise the [finite classification](connected_two_cuts.md#two-marks-in-a-cubic-band) makes it a ladder. Let T be the least power of two strictly above \(2(128C+1)\). In a run of inactive layers concatenate the ladders. Discard every rung with interior size greater than \(128C\), retaining both original rails. Unless the small counterexample is obtained, each remaining rung has a unit price or two prices adding to a dyadic, all costs below \(T/2\). Every nonunit rung price used is at least three by the distinct-tip condition in the layer proof.

If a run has r positions and s discarded positions, the two-image count of [the rung argument](pocket_amplification.md#why-a-sum-of-two-prices-suffices-for-a-rung) gives at most \(s+T/2\) positions with multiple kept prices. Discard these too. Every surviving rung is a unit edge or offers a power at least four. The [aligned bound](mixed_aligned.md#counting-lemma) gives
\[
                         r\le28s+15T+6.
\]
Summing over runs, with a active layers, \(s_{\rm total}\le h/128\), and the number of inactive layers at most their number of positions, gives
\[
                     h-a\le28h/128+(15T+6)(a+1).
\]
Write \(L=15T+7\) and \(\theta=1/(2L)\). If \(h\ge 8L\) this gives \(a\ge\theta h\). Set \(J=\lceil4C/\theta\rceil\). At least \(\theta h/2\) active layers have \(n_i\le J\), by the total cost bound. Call them selected.

## A finite density argument

Choose reference totals \(t_i\), tree cap lengths \(l_i,r_i\), clock positions \(F_i\) and phases exactly as in [the three-position calculation](connected_two_cuts.md#exact-phase-closure-at-three-positions). Let P be the least power of two at least \((C+2)h\). All \(F_i\) are distinct integers in \([0,P)\). The selected clock positions have density at least
\[
                     \alpha=\frac{\theta}{4(C+2)}
\]
in this interval. Let R be a power of two at least \(2048/\alpha\), and put \(k=\lceil2R/\alpha\rceil+1\). One choice for the theorem is
\[
             H_*(C)=\max(8L,\ 400C,\ (4J+8)R^{k+1}).
\]
Indeed suppose \(h>H_*(C)\). In particular the three-copy graph on at most \(384C+2\) sites, if available, is strictly smaller. Starting at the whole clock interval, divide into R consecutive equal subintervals. If a child has density below \(\alpha/2\), another has density at least the current density plus \(\alpha/(2R)\). Descend to it. There can be fewer than k descents, and by the chosen bound the integer divisions do not run out. We reach a dyadic block of length \(Ru\) with \(u\ge4J+8\) in which every child has density at least \(\alpha/2\).

Put \(D=Ru/4\), a power of two. Choose any selected positions in children numbered
\[
                         0,\quad R/4-4,\quad R/2-8
\]
from zero. Consecutive gaps are in \([D-5u,D-3u]\). Between any two chosen positions there are at least
\[
          (R/4-5)\alpha u/2\ \ge\ 100u
\]
selected positions strictly inside, using whole intervening children. Two of the three chosen positions have the same phase. The reference length between their two layers differs from the clock gap by an amount in \([-J,2J]\). Thus the deficit to D for neighboring choices or to \(2D\) for the outside choices is even and lies between zero and \(11u\). The available even adjustments reach at least \(100u-1\). This closes a single physical simple dyadic.

Only the selected positions require bounded cap costs. Arbitrarily expensive layers between them contribute their actual through costs to the clock and are never omitted in the cycle.

## A sharper effective dependence on the mean

The [integer selection lemma with its entropy refinement](discrete_scales.md#sharper-dependence-by-counting-at-nested-scales) improves the above bound to
\[
                      h\le \exp\!\bigl(O((1+\log C)^2)\bigr)
\]
with the same small comparison alternative. Here are explicit parameters, to avoid relying on an unspecified constant in this use.

Keep T, L, \(\theta\), J and the selected active layers of the first section, requiring \(h\ge\max(8L,400C)\). Partition those layers by the triple
\[
                      (r_i-t_i,\ l_i,\ F_i\bmod 2).
\]
There are at most \(K=2(2J+1)(J+1)\) types. In a largest class take the first, fourth, seventh and so on. The number r taken is at least \(\theta h/(6K)\). For \(r<2\) this already bounds h. Otherwise translate the selected clock positions to start at zero. Let m be their maximum, so \(m\le(C+2)h\), and
\[
                  \rho=\frac r{m+1}\ge \rho_0
                        :=\frac{\theta}{6K(C+3)}.
\]
For two taken positions with indices \(u<v\) in this new list, the reference cycle length is their clock difference plus the fixed integer \(c=(r_i-t_i)+l_i\), with \(|c|\le2J\). It is even by phase equality. At least \(3(v-u)-1\) intermediate layers are active, so all additions \(2j,\ 0\le j\le v-u\) are physically attainable. This is exactly the integer selection lemma with step two and common correction c.

Put
\[
 b=\lceil\log_2(1024/\rho_0)\rceil,\quad
 Z=\left\lceil(b+4)(1+2\cdot1024^2\log(2/\rho_0))\right\rceil,\quad
 Q_*=\max(4,4J,32/\rho_0),
\]
where the unmarked logarithm is natural. Every dyadic from \(Q_*\) to m is eligible and must be exceptional, since none is realized. Thus \(m<2^{Z+1}Q_*\). A valid replacement for the earlier \(H_*(C)\) is the ceiling of
\[
             \max\left(8L,\ 400C,\ \frac{6K}{\theta}
                                   (1+2^{Z+1}Q_*)\right).
\]
Here L is linear in C, J and K are polynomially bounded in C, and \(1/\rho_0\) is polynomially bounded in C. This gives the claimed dependence.

In particular if the connected layers occupy a total of V physical vertices, in the absence of the smaller cubic alternative one has
\[
                      h\le V\exp(-\Omega(\sqrt{\log V}))
\]
for large V. Take \(C=\lceil V/h\rceil\). This is immediate for \(h\le\sqrt V\), and otherwise follows by inverting the preceding bound. The inverse estimate uses connected layers with no upper order cutoff on an individual layer.
