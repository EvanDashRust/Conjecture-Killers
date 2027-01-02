# Integral separators with a linear charge for original damage

2 January 2027 UTC. In [the integral route argument](expander_integral_routes.md) a sequence of binary time shifts on one avoiding path could charge all failed prices at each step. Instead choose the next near time **after** solving for a power, reducing the remaining time by a fixed fraction. A large error at a step now either charges its own skipped time interval, or a local positive density of failed prices on the original geodesic. We pay the union of the height intervals covered.

## 1. Two scales and one path support

Use the finite graph X, order n, slopes, \(h=\lceil\log_2(2n)\rceil\) and distance r of [the bisection argument](metric_damage.md). Take
\[
                         R=\lceil C_\mu rh\rceil
\]
above its exceptional-level threshold, with \(C_\mu\) sufficiently large. Fix a common positive \(\epsilon<\min(1/20,\mu/10)\) as lower tolerance, and suppose the summed failed-distance bound F applies to the indicated disjoint two-ball tests at r and at R separately. At R ask also that a fixed number of paths of cost \(O(R)\), all with their open sites strictly in both R-balls, carry the price interval in their union. Take r sufficiently large for rounding. The implied constants may depend on the slopes and support bounds.

For each fixed geodesic P of length d from o to v, put
\[
      f(x)=d_X(o,x),\qquad
      g(x)=\max\{j:x\text{ reaches }v\text{ in }X[f\ge j]\}.
\]
As in [the projection argument](expander_route_support.md#1-a-projection-on-all-real-vertices), g is 1-Lipschitz with \(g(P_i)=i\). At every edge increasing g the f and g values agree at both ends.
There is a fixed physical subgraph S containing P of order \(O(d+1)\), with at most \(O(R+l)\) sites over any l consecutive g-levels, for which the following holds. Given disjoint intervals of g-levels \([a_i,b_i]\) of lengths \(l_i\ge C_0 Rh\), call an interval bad if
\[
               S_i=\{x\in S:a_i<g(x)<b_i\}
\]
does not separate \(\{g\le a_i\}\) from \(\{g\ge b_i\}\) in X. Then
\[
                   \boxed{\sum_{\rm bad}l_i\ll F.}             \tag{1}
\]
In particular every g-interval longer than \(C_1(Rh+F)\) admits the stated integral separator. There is no stretch restriction on paths avoiding the proposed separator. If the range of g is shorter than this threshold the last assertion is vacuous.

Construct S as before, adjoining the fixed lists on successive complete R-windows of P, keeping failures and the last remainder unchanged. Restrict the support to the actual used edges of the available paths when needed, so every vertex belongs to a retained path of the stated cost. All open sites have g-levels strictly between those of their poles by the two distance witnesses. This proves the order bounds. Fix M larger than the path price coefficient by at least 20.

## 2. Notation on bad intervals

Use [the shortest avoided path and connectors](expander_integral_routes.md#2-choosing-the-shortest-avoided-path) at scale R. We record the data to make clear exactly how the localization works. For each bad interval write l for its length. Pay those having at least \(l/10\) exceptional levels directly from [the bisection estimate](metric_damage.md#3-motion-in-a-bisection). A level u is exceptional here if a site with \(g=f=u\) has X-distance greater than R from \(P_u\). The two sites belong to the same level part so there are \(O(F)\) such levels.
On each remaining bad interval \([a,b]\) take a shortest path in \(X-V(S)\) witnessing the interior crossing, first choosing any available pair of ends at levels \(a+1,b-1\). Keep a subpath in levels \([a+100MR,b-100MR]\) going between those levels. Use the last visits before the upper end to the lowest and highest interior nonexceptional levels as new ends. Their g-displacement is at least \(l/2\) on increasing \(C_0\). By the increasing-step property both ends are within R of S. The retained path W is geodesic in the full deletion.

Write \(H(t)=g(W_t)\), interpolated linearly in time. Call an integer j near when \(d_X(W_j,S)\le10R\). For each near j fix a real connector of cost \(h_j\) between \(W_{s_j}\) and \(P_{a_j}\), internally off both paths, with
\[
    |s_j-j|\le10R,\qquad |a_j-H(j)|\le MR,\qquad
                                    1\le h_j\le MR.              \tag{2}
\]
Follow a shortest connection from S to \(W_j\) until first hit on W, and extend in S to first hit on P along a supporting path. In particular the only part outside S is an initial tail of length at most \(10R\) from the W tip. All levels used by the connector lie within MR of \(a_j\).

Use the original fixed-grid tests on P. Let \(p(I)\) denote the total lengths of failed R-windows inside this bad interval whose closed height ranges meet an interval I. Write \(p_*\) for the total failed P length wholly inside the bad interval.
On W use consecutive R-windows which have no near times. These windows are geodesic in X and all their open-ball witnesses avoid S. Their tests are disjoint in alternating colors by the distances in \(X-V(S)\), including disjointness across the selected bad intervals by the height margins. Let \(w_*\) count total failed length here, and \(w_G\) the part in a specified gap between consecutive near times. Thus
\[
                       \sum(p_*+w_*)\le4F .                     \tag{3}
\]

For consecutive near times u,k write \(G=k-u\). The proof of [the length bound away from S](expander_integral_routes.md#4-a-long-time-away-from-the-supports-is-impossible) gives
\[
           G\ll R+w_G+p([H(k)-G-2MR,H(k)+G+2MR]).               \tag{4}
\]
Indeed it uses only W windows between u and k with both end margins of \(40R\), and P windows between \(a_u,a_k\). Both P tips belong to the displayed height interval by (2). If their distance on P exceeds \(2MR\) use both disjoint connectors with the two rails. Otherwise connect the W hits by a single path trimmed inside the two connectors and short P arc. Successful changes on W avoid S and the two connector tails by the time margins. Successful changes on P use S and miss the connectors by the height margins of \(3MR\). Thus if G were too large for this bill, their signed excesses of at least \(\mu R/2\) per retained window would pay for all fixed portions on the same simple cycle. This proves (4) including gaps too small to perform this test.

## 3. Choose the *next* near time

Start at the first time on W. At a current near time j with at least four remaining steps choose D the greatest power of two no larger than the remaining time. By continuity take \(y\in[j,j+D]\) with
\[
            y-j+\tfrac32 b'=D,\qquad b'=|H(y)-H(j)|.
\]
Take k the first near time at or after y, set \(G=0\) if \(k=y\), and otherwise take G the length of the entire gap ending at k. In the zero case take \(w_G=0\). Then \(0\le k-y\le G\). Proceed from k. Since \(y-j\ge 2D/5\) by Lipschitz continuity, this takes \(O(h)\) steps before a possible last part of length below four. Each positive G used is different.

Let
\[
                          U=\max(b',G).
\]
The two heights of this step differ by at most \(2U\). For a sufficiently large constant K, if \(U>KR\), associate the interval \(I=[H(k)-6U,H(k)+6U]\) to the step. We have
\[
                            U\ll p(I)+w_G .                     \tag{5}
\]
Indeed if \(b'\le 1000(M+1)G\), then (4) gives (5) since its height interval lies in I, absorbing the R term at the chosen K.

Otherwise \(b'>1000(M+1)G\) and \(U=b'>KR\). Use (2) at j and k, with \(L=|a_k-a_j|\). We have
\[
     |L-b'|\le G+2MR,\qquad
     \big||s_k-s_j|-(y-j)\big|\le G+20R .
\]
Thus \(L>2MR\), and the two W hits are distinct since \(y-j\ge b'\).
The connectors and intervening P and W portions give a single simple cycle by §2. Its length before variation is
\[
             L+|s_k-s_j|+h_j+h_k
                      =D-\tfrac12 b'+O(G+MR)
\]
where the error in absolute value is at most \(2G+(4M+20)R\). It needs an increase in \([0.4L,0.6L]\). Every P window used between the tips has heights in I. Unless \(p(I)\ge L/10\), at least \(0.8L\) of the P portion has full successful windows with clearance \(3MR\) at the ends. The changed paths lie in S, miss the connectors and are simultaneous on this cycle. Use on each the full range of integer increases from \(\lceil R/20\rceil\) through R. Their sum attains the required integer exactly, impossible. This proves (5).

## 4. Count projected levels, not elapsed times

The entire interval between the initial and final heights is covered by the intervals between the heights of successive steps, including the last part. Steps with \(U\le KR\) and that last part cover \(O(Rh)\) length. Among the other steps keep disjoint I in descending U order. The triple enlargements of the retained I cover all of them. Thus
\[
                  l/2\le O(Rh)+O\left(\sum_{\rm kept}U\right)
                       \ll Rh+p_*+w_* .
\]
For the last inequality use (5). No positive time gap G is reused, and a failed P window meets at most two of the disjoint I, each much longer than the window. Take \(C_0\) sufficiently large and sum via (3), including the initial exceptional-level charge. This proves (1). In particular binary fragmentation of elapsed time has charged the original damage only a bounded number of times.

## 5. Removing the loss in arbitrary slopes

With [the aggregate choices](metric_damage.md#4-application-to-damage), use the bounded supports of [the binary proof](expander_binary_intervals.md#2-linear-support-for-the-protected-test). We have \(F=O(1+z)\) at both scales, either by a fixed sufficiently high rank power or by the same final quantitative step at both distances. Consequently
\[
         Rh+F\ll_c z+n^c,\qquad
           \text{or}\qquad Rh+F\ll z+\exp(C'\ln^{3/4}(3n)) .
\]
There is no local-log, small-order or extra low-count hypothesis in this use of the global version. Thus on the assumptions of [arbitrary slopes](radial_arbitrary_slope.md#1-statement), in its fixed-c statement the threshold can be taken to be
\[
                    \boxed{d\ge C_{A,c,\epsilon}(z+n^c).}        \tag{6}
\]
Use the second scale above with its additional uniform inputs instead if desired.

Indeed take a denying sequence with the ratio of d to the right-hand scale diverging. In the [passage to actual blocks](radial_arbitrary_slope.md#3-passing-to-many-actual-2-connected-blocks) use cuts over bands of width \(O(Rh+F)=o(d)\) by (1). The required short odd-parity cycles have order \(O(z+n^c)\) or the corresponding quantitative scale by the fixed-slope protected test and its isometric-cycle argument. Hence the central section of each band stays in one actual 2-connected block. The losses in these individual blocks are \(O(z+Rh+F)=o(d)\), since we keep the original end cuts and charge detached branches under the same strict order checks. The next gap test at those individual blocks is just the [basic factor two](radial_jump_gap.md#1-statement) with its **linear** loss term. All remaining margins and price choices there are unchanged.
In particular all gap results using this arbitrary-multiple test alone for the price input, including [the strict three-halves test at a prescribed pair](shared_jump_equality.md) and [the proper test on all label pairs](shared_jump_exits.md), admit \(z+n^c\) or its quantitative version in place of \(z\ln^2(2n)+n^c\). Retain the external cost in the latter case. These conclusions use original lows before the guarded tests. They do not treat an arbitrary subgraph losing its own stars as a guarded test.

For finite reproduction use [the bisection and shift checks](metric_damage_check.py) and [receipt](metric_damage_check.txt), together with the [original connector controls](expander_route_checks.txt).
