# A finite depth bound from gaps in nested color sets

1 January 2027 UTC. This gives a deterministic, quantitative replacement for [stationary depth](../../astra63/stationary_depth.md) in [the bounded-ratio argument](radial_uniform_detour.md#2-uniform-shallow-binary-descent). It allows individual move maxima comparable to the whole root price. The new observation is that bad scales of a color can be charged to nested complementary intervals on **one chosen descent**. The only graph comparisons are the two stated offset tests, with a single fixed donor and finite repetition budget.

## 1. Tree and bound

Use a finite full binary tree of depth h. At v let \(L_v\) be a nonempty positive integer menu, with root maximum p and all node minima at least \(\nu p,\ 0<\nu\le1\). For each edge from v to child x give a finite nonempty set \(M_x\) of positive integer prices. At a split with children x and y use
\[
        L_v=(L_x+M_x)\cup(L_y+M_y),\qquad
         (L_x+L_y+c_v)\cap\{4,8,16,\ldots\}=\varnothing ,
\]
for an integer \(0\le c_v\le\max M_x+\max M_y\). Either both moves are \(\{2\}\) with closure 4 (plain split), or at least one move has consecutive choices. Every node contains a power of two of at least four. All powers in \([\nu p/2,2p]\) constitute the palette. For a power D put \(R_v(D)=D-L_v\). Then
\[
         R_v(D)=(R_x(D)-M_x)\cup(R_y(D)-M_y),\qquad
                             c_v\notin R_x(D)+R_y(D).          \tag{1}
\]

Take an integer \(V\ge2\). On each **nonroot** node v and every positive integer t with \(Vt\le\nu p-1\), require that for some palette power D there is an offset
\[
                         2t\le r\le(V+1)t,\qquad r\in R_v(D).    \tag{2}
\]
Only the specific scales in §2 will be used. In a physical tree as in [the uniform detour proof](radial_uniform_detour.md#1-statement-and-additional-finite-data), one may take V to be the order of any fixed ordinary donor. Each child omits at least \(\nu p-1\) root sites by the sibling's minimum length and at most two shared sites. The ring with t copies gives offset \(1+t(1+L_P)\) in sumset notation, which lies in the displayed range, with the power at most \(p+1+tV\le2p\). The unshifted power comes from identifying the poles when \(\nu p\ge3\). Neither test requires room for a donor at the unsplit root.

**Bound.** For fixed \(\nu,V\),
\[
                h\ll_{\nu,V} p\sqrt{
                       \frac{\ln\ln(4+p)}{\ln(2+p)}} .            \tag{3}
\]
The finite threshold in §2 applies directly without asymptotics. In particular the height input for [route selection](radial_uniform_detour.md#3-a-signed-interval-at-bounded-price-ratio) can be read with no stationarity assumption in this step.

## 2. Numerical thresholds

Fix \(0<\eta\le1\). Put
\[
 \begin{split}
   &s=1+\lceil\log_2(4/\nu)\rceil,\qquad
        B_0=0,\quad B_i=4^i(4B_{i-1}+16),\qquad B=B_s+1,\\
   &\alpha=\eta/(16B),\quad \rho=\alpha/100,\quad
      H=\lceil1/\alpha\rceil,\quad M=V+3,\\
   &K=\lceil4(M+1)/\rho\rceil,\qquad
      J=s+1+\lceil4s(M+1)/(\alpha\rho)\rceil,\qquad
      t_j=\lceil10(H+1)/\rho\rceil K^{j-1}\quad (1\le j\le J).
 \end{split}
\]
We claim \(h<\eta p\) when
\[
               p\ge\max\{4B/\eta,\,8/\nu,\,((V+1)t_J+1)/\nu\}.       \tag{4}
\]
These are explicit finite choices. The intentional slack permits integer rounding in every scale calculation.

By [the plain-subtree lemma](../../astra63/binary_frontier.md#2-a-bound-on-plain-subtrees), no full plain tree of depth \(B_s\) exists since the palette has at most s powers. This is the elementary induction using the zero-offset colors and (1). All other estimates follow here.

Assume \(h\ge\eta p\). Choose a descent as follows. Whenever B levels remain, go through a shortest string of plain moves to a nonplain split, at distance less than B. If either outgoing maximum exceeds H use a move with such a maximum. Otherwise take a move with a unit pair. Each such round uses at most B levels. Finish the remaining tail arbitrarily. On the chosen ray the sum of move maxima is at most p by the menu inclusions. There are at most \(p/H\) expensive rounds and at least \(h/B-1\) rounds in all. Hence at least \(4\alpha p\) ray positions i have a unit pair on the selected edge and both move maxima at most H. Keep the last positions of those inexpensive rounds as the set I.

Write \(v_i\) for the visited nodes, starting at index zero. At every \(i\in I\) take the lower price of one unit pair as baseline. On other edges take any move price. Let \(S_i\) be the sum of these baselines up to \(v_i\), excluding its outgoing edge. All \(S_i\) lie in \([0,p]\) and are strictly increasing integers. Between any two indices the actual move-sum menu along the chosen ray contains its baseline plus every integer from zero to the number of I positions on that part. This uses the stated independent menu lifts along a single descent.

## 3. Two finite counting facts

**Density at the starting point.** Except for at most \(16\rho p\) positions \(i\in I\), for every j the interval
\[
                   [S_i,S_i+t_j)
\]
contains at least \(8\rho t_j\) coordinates from I. To prove this, choose one witnessing interval for each bad start. Repeatedly take the leftmost remaining start and delete all remaining starts inside its interval. The chosen intervals are disjoint and lie in \([0,2p]\) since \(t_J\le p\). They pay at most \(8\rho\) times their total length in bad starts. Denote the surviving good positions by \(I_*\). In particular \(|I_*|\ge3\alpha p\).

**Gaps in nested sets.** Suppose \(F_1\subseteq\cdots\subseteq F_J\) are finite sets of integers in \([0,p]\). Count pairs \((x,j)\) with \(x\in F_j\) such that \([x,x+M t_j]\cap[0,2p]\) contains an open interval of length \(\rho t_j\) missing \(F_j\). There are at most
\[
                               4(M+1)p/\rho                    \tag{5}
\]
such pairs. Indeed at level j take the complementary gaps of \(F_j\) in \([0,2p]\) of length at least \(\rho t_j\), using 0 and \(2p\) as extra breakpoints. Gaps at later levels lie within gaps of every preceding level, and if retained they were inside retained gaps there. Form their containment forest, recording identical gaps at different levels separately. Leaves have disjoint interiors. Assign every gap to one descendant leaf, possibly itself. Gaps assigned to a given leaf lie on one chain and their scales sum to at most twice that leaf's scale since \(K\ge2\). Summing, all the assigned scales total at most \(4p/\rho\).

An offending x cannot be inside the complementary gap giving its witness. It lies between its left end minus \(M t_j\) and its left end. These are at most \((M+1)t_j\) integer possibilities. This proves (5). In particular the estimate permits the color sets to **grow** at every scale. Boundary ties at a gap end cause no problem.

## 4. Repeating a color forces the prohibited sibling sum

For every power D in the palette and each scale j define
\[
            F_j(D)=\{S_i:i\in I,\
                  R_{v_i}(D)\cap[-\rho t_j,\rho t_j]\ne\varnothing\}.
\]
These are nested. At \(i\in I_*\), let y be the other child of \(v_i\), and use (2) there at each j, choosing one such \(D_j,r_j\). At all but at most s scales the color has occurred earlier at this **same** child. At a repeated scale put \(D=D_j\). By lifting the earlier offset through any one move to y, (1) gives
\[
                  S_i\in F_j(D),
       \qquad (V+1)t_{j-1}+H\le \rho t_j .
\]
For the **current** offset \(r_j\) put
\[
                   Z=S_{i+1}+r_j-c_{v_i}.
\]
Then \(Z-S_i\) lies between \(2t_j-2H\) and \((V+1)t_j+H\). Also \(Z\le 2p\) since \(S_{i+1}\le p\) and \(r_j\le (V+1)t_J\le p\) by (4).

We claim the interval
\[
                         (Z-5\rho t_j,\ Z-4\rho t_j)
\]
misses \(F_j(D)\). Its left end exceeds \(S_i+t_j\), and it lies below \(S_i+M t_j\). If \(S_l\) belonged to it, take \(r'\in R_{v_l}(D)\) with \(|r'|\le\rho t_j\). Between indices \(i+1\) and \(l-1\) there are at least \(8\rho t_j-1\) retained unit choices, since \(i\in I_*\). We may therefore increase the baseline on that part by the integer
\[
                  \Delta=Z-S_l+r'\in [3\rho t_j,6\rho t_j].
\]
This makes \(r'-(S_l-S_{i+1})-\Delta=c_{v_i}-r_j\) an offset in the **chosen** child \(v_{i+1}\). Together with the actual sibling offset \(r_j\) it contradicts (1). The two prices used for that closure belong to different children. The baseline for the edge at i itself is not part of the chosen adjustment.

So each repeated color costs a pair in (5). By the lower count there are at least \(3\alpha p(J-s)\) such pairs, whereas all s possible colors together pay at most \(4s(M+1)p/\rho\). This contradicts J and proves the claim.

## 5. Rate and scope

For fixed \(\nu,V\) the logarithm of the required lower cutoff in p is \(O_{\nu,V}(\eta^{-2}\ln(2/\eta))\). Take \(\eta=h/p\) when h is positive, observing \(h\le p\) by the cost of a descent. The finite result gives
\[
                    \eta^2\ln p\ll_{\nu,V}\ln(2/\eta).
\]
If \(\eta\le(\ln p)^{-1/2}\) the assertion (3) is immediate. Otherwise \(\ln(2/\eta)=O(\ln\ln(4+p))\). This proves (3). An arbitrary physical split tree in the finite detour class needs only the fixed donor order in (2). In an abstract denial sequence one earlier root provides such a fixed donor for the later trees. In applications with an independently available bounded donor this is a finite bound in the donor order and the ratio parameter alone.

The proof does not give a bound in terms of the number of available colors alone without the offset condition (2). It does not apply the plain-subtree argument to a split whose other branch has a large move. The branch choice in §2 pays those moves explicitly.
