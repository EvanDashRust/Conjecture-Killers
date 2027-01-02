# Fewer new edges by changing the edit scale on the way to a power

2 January 2027 UTC. In [the unit survival test](expander_surviving_units.md) use a different ratio of old to new edges in each band of remaining distances to the target. This reaches the power \(1/3\) for the allowed active window length, starting with the same two-thirds editing argument.

## 1. A tunable edit

Use a simple connected graph with bisection at \(T=n^{o(1)}\). Let M be polynomial in n, by which we mean \(n^\beta\le M\le n^{O(1)}\) for some fixed \(\beta>0\). Work on a simple cycle of current order \(m\in[M/2,M]\) with a specified edge e. For any fixed \(0<\nu<1/12\), let
\[
             M^{2/3+\nu}\le G\le M/2,\qquad
                           F=G^3/M^{2+\nu}.
\]
There exists a strictly shorter simple cycle through e, dropping u old undirected edges and inserting v new edges, with
\[
                             F v\le u\le G.                      \tag{1}
\]
A proper subset of the old edges cannot be a simple cycle. Thus \(v\ge1\), and \(F\ge M^{2\nu}\).

Use [the ratio proof §6](expander_edit_ratio.md#6-stronger-ratio-via-the-short-interruption-lists) with \(m'=m-1,\ g=\lfloor G/2\rfloor,\ k=1+\lceil m'/g\rceil\), and replace the lower ratio in that proof by F. We give the checks governing the now independent parameters. With
\[
 r=\lceil100(T+1)\rceil,\quad A=\lceil100rF\rceil,\quad d=100rA,
 \qquad H=\lceil10^5\log_2(2k)\rceil,\quad q=\lceil10^5r\rceil,
\]
we have
\[
               k^3 H q d \le M^{1-\nu+o(1)}=o(m'),\qquad
                              k=O(M/G).
\]
In particular \(g/(Hd)\to\infty\), \(d=o(g)\). The estimates do not require k to grow.

Indeed in a denial of (1) every allowed ear of price through \(6r\) and span at least A has span at least g. Otherwise its removal-to-insertion ratio is at least F. Thus the long-span coverage and rank projection have the same clearance d. At two price lists through r and \(2r\) all the direct, reversal and merged-circuit tests of the [interruption estimate](expander_channel_forest.md) as used in the ratio proof drop fewer than g edges, with a loss of more than \(2d\) per indicated group in the multi-link reversals at cost at most \(8r\) per group. In the merged test the corresponding figures are \(20d\) and \(6r\) per participating rectangle. All are prohibited. Consequently use the same \(J=kH,\ R=10^9d,\ U=\lceil\sqrt{m' q R/J}\rceil\) in the trimming step. They satisfy \(R=o(U)\) and
\[
        k^2d+q(J+m'/U)R+JU
                 \ll k^2d+qJR+\sqrt{m'JqR}+J=o(g),
\]
by the displayed \(k^3Hqd\) estimate. In the resulting path, the separate ordinary and mixed changes each lose more than F times their new costs by the same \(d/r\) margins. All other joins use old edges. This gives a strict shortening satisfying (1), the desired contradiction. The use of e throughout is legitimate in a simple cycle of the original graph and no new price assumption is used.

## 2. Approaching the target at varying ratios

Let D be any integer between \(M/2\) and M. Start with a simple cycle of length M. Put \(Q=\lceil M^{2/3+\nu}\rceil\). Until the first length at most D apply (1) on the current cycle with
\[
                       t=m-D,\qquad G=\max(Q,t).
\]
One may use the same retained edge in every application. When \(t\ge Q\) there can be no crossing to a smaller value than D because \(u\le t\). On first crossing, the preceding and final prices are both within Q of D. A cycle of price exactly D is allowed as an endpoint in this graph calculation. If \(D=M\) no move is needed.

In a band \(2^i Q\le t<2^{i+1}Q\), \(i\ge0\), the total decrease \(u-v\) over its steps is at most \(2^{i+1}Q\). Therefore the sum of the inserted edges v there is at most
\[
                         \frac{4M^{2+\nu}}{(2^iQ)^2},
\]
using \(v\le (u-v)/(F-1)\le 2(u-v)/F\). For \(0<t<Q\) the decrease including the last overshoot is at most \(2Q\) and the same bound at \(i=0\) works. Thus the entire chain is finite with
\[
               \boxed{\quad \sum v=O(M^{2/3-\nu}),\qquad
                 |m_{\rm last}-D|\le Q .\quad}                  \tag{2}
\]
The first estimate holds for every prefix, independently of how many changes are made.

## 3. Unit windows and numerical consequences

Take X dyadic-free and D the greatest dyadic at most M. For active windows of length at most W, total covered length J, as in [unit survival](expander_surviving_units.md#1-a-sparse-set-of-short-active-windows), there is a bound
\[
                   J\le M-D+O(W M^{2/3+\nu}) .                  \tag{3}
\]
Indeed on first crossing use the last cycle. If b is its number of edges outside the original cycle, \(b\le\sum v\). The number of original edges lost is at most \(M-D+Q+b\). There are at most \(2b\) partially retained windows and at most b otherwise intact windows whose replacement meets an outside site now in use. An intact window is contiguous on the new cycle since both edges at its internal positions are present. Hence there are at least
\[
                     (J-M+D-Q-b)/W-3b
\]
usable changes there. If at least Q changes survive, taking precisely the deficit gives one genuine simple dyadic cycle, impossible. This proves (3). The reversed sign case uses the preceding cycle. For mixed signs count intact windows on the preceding cycle and drop additionally the windows affected by the last edit. At most Q old edges are lost, with at most \(O(b+\sum v)\) extra partly hit windows or new intersections. If more than \(2Q\) usable windows with the same choice of signs survive over both tests in total, one sign occurs at least Q times and can be used on the appropriate cycle. The same estimate follows. Shared edges internally on an alternate's own interval are allowed as in [the original versions](expander_surviving_units.md#2-two-variations).

Consequently if \(M\ge n^\epsilon\) and \(W=o(n^\delta)\), \(0<3\delta<\epsilon\), then \(J\le(1/2+o(1))M\). Take \(\nu>0\) sufficiently small for \(\delta<\epsilon(1/3-\nu)\). The following changes use only this power range.

* In [the terminal gate test](expander_timed_gates.md#1-result) use \(c_e=3\), so every \(\tau<\lambda/3\) in [the width theorem](timed_width.md#1-result) is allowed, and \(w\le (1+\Delta(X))^{69} n^{o(1)}\). The poor linkage alternative supplies degree and duration at least \(w^\tau\) at its paid sites. The exponents \(1/23\) and \(\lambda/3\) are both strict.
* In [the closed-cell bound](port_induced_width.md) the powers 4 and 5 on R in (1) and (2) become **3 and 4**, since an endpoint connection of subpower cost still yields an active arc of length at least \(R^3 n^{\eta-o(1)}\) from a path of at least \(R^3 n^\eta\) names. There is no change to the count of neighboring cells.
* Replace \(R^4\) by \(R^3\) in H in [the mixed-incidence test](shared_port_mixed.md#1-physical-statement) and \(L^4\) by \(L^3\) in the [untested path bound](shared_port_runs.md#1-projection-and-statement). Indeed one uses \(W^3\) in the first circuit threshold, giving at least \(3x+2\epsilon-o(1)\) as the exponent of the cycle when the window exponent tends to x. For untested runs the corresponding activation window is at most \(2L\). The large-term calculation, exterior price and number of iterations use their previous inequalities.

[The controls](edit_target_check.py) and [receipt](edit_target_check.txt) test band charges and actual losses across a nonconstant sequence of edits. No order guard is changed by choosing the edits adaptively.
