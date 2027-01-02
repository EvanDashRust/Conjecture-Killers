# A linear consecutive interval next to a long physical geodesic

2 January 2027 UTC. Combine [the finite rise test](geodesic_rise.md) and [cheap consecutive choices](expander_geodesic_windows.md) in separate portions of a **single geodesic**. Once the starting interval is wide enough, one can insert a linear total gain at no additional cost at the bottom of the interval. This does not require disjoint connections to a common exterior pair from different geodesics.

## 1. Result

Take X simple, dyadic-free and 2-connected of order \(n\le 2N\) with at most one site below degree three, under the strict numerical comparison. Use the [guarded basis estimate](expander_inherited_cover.md#2-the-interfaces) at \(0<\delta\le1/4\) and the [local test](expander_local_alternative.md#1-the-local-alternative) of the cheap-choice proof. Put
\[
         q=1+1/(1-\delta),\qquad
         r=\left\lceil C(n/d)^{1/q}\ln^{\,2-1/q}(2n)\right\rceil.
\]
There is an absolute C, independent of the comparison order, such that for any geodesic of length \(d\ge 10^8 r^2\) its actual terminal prices contain
\[
          \boxed{\displaystyle
             [\, d+3r^2,\ d+\lfloor d/10^6\rfloor\,]_{\mathbb Z}.}     \tag{1}
\]
Take \(C\ge10^6\) large enough in the proof. All replacements stay in the closed \(4r\)-neighborhood of the geodesic. They work on a section of any longer geodesic with its remaining sites unchanged. For this extension the given continuation is fixed before choosing the replacement paths. More generally any additional exterior vertices to be avoided at distance greater than \(4r\) from the section cause no interference.

In particular at any power scale \(d\ge n^\lambda\) with
\[
                         \lambda>2/(q+2),\qquad 2/(q+2)<1/2
\]
the lead \(3r^2\) is \(o(d)\) and the interval has linear width. The scale requirement is \(d^{q+2}\gg n^2\ln^{4q-2}(2n)\) with sufficiently large absolute coefficient. One can alternatively use exponent \(1/2\) with the indicated logarithmic loss at \(\delta=0\) if using only the trivial disjoint-path bound in the quotient estimate.

## 2. Two different uses of the section

The basis bound at \(D=\lfloor r/20\rfloor\) gives
\[
                  \tau_D\ll 1+n r^{-q}\ln^{2q-1}(2n).
\]
Use the direct proof there with z at most one, so the term \(z\ln(2n)/D\) is bounded. For all sufficiently large C the right side is at most \(d/10^6\), and \(r\ge1000\lceil\log_2(8n)\rceil\). The latter follows since \(2-1/q>1\). Increase C to absorb finite small orders as necessary.

In the first third of the geodesic take consecutive \(3r\)-edge windows for the cheap unit test at \(k=1\). By [its bound (1)](expander_geodesic_windows.md#1-statement) at most \(d/(1000r)\) fail on increasing C, since \(r<n\). The test only needs the rank bound at thresholds below r. If using \(\delta=0\) directly, replace \(\ln(2r)\) in that proof by \(\ln(2n)\), and use the unpartitioned bound above with \(q=2\) at each threshold.

There are more than \(3r\) successes since \(d\ge10^8r^2\). Keep exactly \(3r\). They give independent intervals of width one with both gaps above the baseline between zero and r. Keep the rest of that third fixed. We have obtained a full interval of increments
\[
                           [u,u+3r],\qquad 0\le u\le 3r^2 .
\]
All supports extend safely on the specified geodesic, and any new sites are within \(r/2\) of the corresponding middle.

In the final third take length-r subsegments starting at geodesic coordinates spaced by \(10r\), beginning at \(\lceil2d/3\rceil\), retaining only whole segments. Their \(4r\)-balls centered at the initial sites are disjoint by geodesicity, and disjoint from all alterations in the first third. Forbid all vertices of the rest of the longer geodesic except the two endpoints at each test. This satisfies (1) of [the rise lemma](geodesic_rise.md). There are at least \(d/(32r)\) tests. At most \(2+200(1+\tau_D)/r\) fail, leaving at least \(d/(40r)\) successes. On each success the original segment or one replacement of (2) there gives increments
\[
                           0,\quad g_i,\qquad r/10000<g_i\le3r .
\]
Every combination, including the choices in the first third, is one simple path. Indeed the old path is simple, a replacement misses all other old vertices, and disjointness of the supporting neighborhoods prevents any new intersections. Each translate by \(g_i\) overlaps the current interval since its width is at least \(3r\). The final upper end is at least
\[
                              \sum_i g_i\ge d/400000 .
\]
This proves (1).
