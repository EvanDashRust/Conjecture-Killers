# Polynomial physical extraction with a linear tolerance

31 December 2026 UTC. Written consequence of [direct high pressure](direct_high_pressure.md). Both size bounds and the reciprocal transversal allowance are polynomial. This argument uses no order comparison and no stationary-limit theorem. All constants in what follows are absolute and unevaluated.

## 1. The result

Let R be any sufficiently large integer. Take a finite nonempty simple dyadic-free graph G of order n with d vertices below degree three, and an edge set T with
\[
                                 d+|T|\le n/R.
\]
There are absolute \(C,A\) for which some **actual** connected subgraph B avoiding T has minimum degree at least two, order a and b bivalents satisfying one of
\[
\begin{array}{lll}
     a\le R^{3000}, &\quad b\le C a/R,                           &(i)\\[2pt]
     a\le R^A,      &\quad b\le2,                               &(ii)\\[2pt]
     a\le R^A,      &\quad
       \displaystyle \frac{49}{100}
           \sum_{v\in B}(d_B(v)-R/100)_+\ge b .                  &(iii)
\end{array}                                                     \tag{1}
\]
The first two cases can use a 2-connected B. In (iii) the degrees are internal, and without case (ii) there is at least one actual site above \(R/100\). The third case can require a very large number of bivalents. The first case, even with low fraction of order \(1/R\), is not an unrestricted contradiction.

In particular for **some fixed absolute** \(\theta>0\), taking \(\theta=1/(2A)\) after enlarging A to at least 3000, (iii) implies, for large R and if (ii) fails,
\[
              \frac{49}{100}\sum_{v\in B}
                  (d_B(v)-R/200-a^\theta)_+
                              \ \ge\ b+a^\theta .
\]
Indeed \(a^\theta\le\sqrt R\), and one site above \(R/100\) supplies the additional allowance. There is no early-order exception to the **threshold itself** here. The alternative of another nearly full piece in (i) remains.

## 2. A second minimum at a prescribed fraction

Delete T and thin edges as in [the high-pressure proof](direct_high_pressure.md#1-claim), leaving at most \(2n/R\) low sites. Deny the last two outcomes through the threshold \(R^A\) of that proof. A connected physical subgraph of minimum degree two with at most two bivalents would contain a nonbridge block with at most two bivalents. Indeed an end block can add at most one at its joint and, if there are two end blocks, one has at most one of the old defects off its joint. Thus the hypotheses apply with \(M=R\). Delete the edges at sites of degree above \(2R\), making the low fraction of the remaining graph X at most \(C_0/R\) for an absolute \(C_0\ge1\), by (2) there.

Put \(r_0=R/(100 C_0)\), \(\gamma=1/10000\), and
\[
                    g(s)= C_0/R+20 r_0^{\gamma-1}s^{-\gamma}.
\]
Choose H of least order m in X with at most \(mg(m)\) low sites E. Suppose \(m\le R^{3000}\). If \(m\le r_0/100\), then \(mg(m)<1\), giving (ii) on a component. Otherwise \(g(m)\le C_1/R\) for an absolute \(C_1\). Use the [block sum](concentrated_excess.md#2-bounding-order-if-1-fails-everywhere) on H. Unless (ii) occurs, each nonbridge block has at least three bivalents, the sum of their bivalent counts is at most \(3|E|\), and their order sum at least \(m-3|E|\). This also rules out the possibility of just trees when R is large. Some such block supplies (i) with \(C=6C_1\).

Thus \(m>R^{3000}\). The [least-piece expansion](order_growth_payment.md#2-the-first-minimum) gives vertex expansion at least \(1/t\), \(t=m^{1/1000}\), since
\[
             t\big(g(m)-g(3m/4)\big)
                         \gtrsim R^{\gamma-1}m^{.001-\gamma}
                         \longrightarrow\infty.
\]
Obtain \(J=H-Z\), \(|Z|\le t^{83}\), of expansion at least \(1/(2t)\) with no robust edge. This uses [bare-edge routing](three_port_buffer.md) and the usual [maximal sides](pocket_torso.md#2-separate-all-small-sides-at-once). Write r for the number of robust sites, with \(r=\Omega(m/t)\), and note there are at least \(3r/2\) maximal sides. Each side has order at most \(4t\). Those seeing Z together have at most \(8t^{84}R=o(r)\) sites by the degree bound.

For any other side W of order w we claim
\[
                       |W\cap E|\ge w g(m)+1/2 .                \tag{2}
\]
If \(w\ge r_0\), compare W with its one or two contacts as in [the second minimum](order_growth_payment.md#3-second-minimum-and-linear-loss). Using \(w\le4t\) gives eventually
\[
             w\big(g(w+2)-g(m)\big)
                   \ge 10r_0^{\gamma-1}w(w+2)^{-\gamma}>3.
\]
If \(w<r_0\), a site in E is necessary by [contact pruning](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere). Otherwise the side with its contacts gives (ii), since \(w+2<R^A\). Here \(w g(m)\le 1/100+20(r_0/m)^\gamma<1/2\) eventually. This proves (2). No test through m is needed.

Summing (2) on the j unaffected sides gives
\[
                      j/2\le g(m)(r+o(r))=o(r),
                       \qquad j\ge3r/2-o(r),
\]
a contradiction.

## 3. A packing interpretation

Suppose \(d\le n/(2R)\). At each step choose any small outcome (i), (ii) or (iii), taking T to be all edges used so far. At least \(n/(2R)\) edges in total can be packed in this way, so at least \(n/R^{2A+1}\) regions occur by the order bound and simplicity. Regions can overlap in vertices. No claim is made about a common path or a simultaneous traversal of their menus.
