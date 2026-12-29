# Large V activations occur only directly under the root

29 December 2026 UTC. Written consequence of [true-minimum induction, part 1](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima) and [equality linkage](equality_linkage.md). The latter uses the computer-assisted detour theorems. No assumption of a smallest failure is needed.

## 1. Statement

Use the genuine physical derivation of [the V price theorem](v_minimum_prices.md) at order below N, with maximum opened logical circumference at most M and every proper raw occurrence offering a consecutive interval \([l,2l+1]\). Let \(H=M/\gamma\) and take K as in its part 1, so \(256H\le K\le513H\). Use **any** such interval at a given occurrence, without minimizing its lower endpoint.

If \(l>K\) at a raw occurrence Y with immediate parent X, then X must be the root. Moreover there is a power D, independent of the exterior choice, such that on deleting Y internally from X one obtains
\[
       \text{one leaf lead on each side of a block F},\qquad
       l=D-d-1,\quad p=2d-2,
\]
where \(d,p\) are the true shortest and longest lengths in F between the two lead contacts. The two X terminals are precisely the two spare bivalents of F off these contacts. In particular F contains the classified [equality subgraph](equality_linkage.md). The endpoints \(l-1\) and \(2l+2\) are both absent from Y.

More generally, under this configuration **every** exterior X return, even one obtained outside the derivation, has length strictly greater than \(D+d-1-T\), where \(2d-2\le T\le12d\) is the length of a fixed physical linkage in F. Here a return means a simple path meeting X exactly at its two terminals, using no X edges, in a dyadic-free supergraph. One must have \(D+d-1-T>K\) with the constants above.

## 2. The immediate exterior of Y

Take any logical circuit of the opening of X through the slot containing Y. Unpack all k raw terms and u actual edges or paid units on that circuit, writing \(w=u-k\le M\). Hold Y on its chosen interval, of width greater than K. The other terms on the circuit have true gaps at most K by part 1 of the V price theorem. Adding their full menus maintains an interval because each new sequence of translates overlaps or abuts. Its upper endpoint minus twice its lower endpoint is negative by the dyadic cycle exclusion. Thus for the other terms of true extrema \(d_i,p_i\),
\[
             0>1-u+\sum_{i\ne Y}(p_i-2d_i)
                           \ge\gamma\sum_{i\ne Y}p_i-w.
\]
Consequently the other terms have summed maxima at most H and there are at most H of them. The whole physical exterior of Y on this circuit costs at most
\[
                        M+2H+1\le4H .                          \tag{1}
\]
The same estimate holds for every simple return through the graph left on removing the edges and open interior of Y in X. Indeed these returns use a circuit through the indicated slot by the [physical projection](linear_activation.md#3-a-single-dominant-occurrence), including every companion term and every lead. There is at least one such return and the exterior graph is connected.

For each actual return cost h the interval \([l+h,2l+1+h]\) avoids the powers. Its preceding power must exceed l and be less than \(2l\), since \(h\le4H<l\). Thus there is one common power D, with
\[
                        D-l+1\le h\le 2(D-l)-2.                \tag{2}
\]
In particular the exterior extrema obey \(p'\le2d'-4\).

Use the [leaf test](linear_activation_two.md#one-remaining-term). The two Y poles are leaves of this exterior and have distinct inward neighbors \(s,t\). Indeed if either is not a leaf the terminal deficit is at most three, giving \(p'\ge2d'-3\), and coincident inward neighbors at two leaves would give \(d'=p'=2\). Remove the two leaves. The remaining connected F has terminal deficit at most two at \(s,t\), since for each neighbor its old internal deficit becomes exactly its new terminal deficit. Hence \(p=p'-2\ge2(d'-2)-2=2d-2\). Equality follows throughout and \(l=D-d-1\). Combining \(l-1\) with the minimum return, or \(2l+2\) with the maximum, would hit D or \(2D\) respectively.

By [the equality accounting](site_deficit.md#recovering-the-gcd-in-the-site) the block chain of F between \(s,t\) consists of one 2-connected block with exactly two internal bivalents. There can be no other part hanging from it, since any such part would remain hanging from the same joint in X, contrary to 2-connectivity. Thus F itself is this block and its two ends have degree at least two. The original X terminals are distinct from the two Y poles, each of which has its two Y incidences and the exterior leaf lead. Nor can an X terminal be s or t, which have at least two F incidences plus one lead. All other F sites retain their full X stars, so the spares are exactly the two X terminals \(a,b\).

## 3. Returning around X

Use [equality linkage](equality_linkage.md) in F, at its actual degrees. It gives two disjoint paths from \(a,b\) to \(s,t\) of combined length T between \(2d-2\) and \(12d\). Joining these by both leaf leads and the activated Y passage gives actual X terminal prices filling
\[
                    [l+2+T,\ 2l+3+T] .
\]
For any exterior return of price r these give genuine simple cycles of every length in
\[
                   [D-d+1+T+r,\ 2D-2d+1+T+r].
\]
The exact condition to hit \(2D\) is
\[
                         2d-1\le T+r\le D+d-1 .                \tag{3}
\]
The left inequality always holds because \(r\ge1\).

For clarity, \(D+d-1-T>K\) follows already from \(l>K\) and the room between K and the **next power** D. Write \(P\ge256H\) for the initial power in [true-minimum induction](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). Then \(K=\lfloor P+M/2\rfloor\) and \(D>K\) imply \(D\ge2P\). Now \(d\le4H\) by (1), and \(D+d-1-T\ge2P-44H-1>K\).

If X were proper, take a logical circuit of its parent's opening through the slot containing X. Use true minima on that entire circuit. Removing only the X passage leaves a return meeting X just at its two terminals and using no X edge, with all leads and identifications counted. Its price is positive and at most K by true-minimum induction. It satisfies (3), a contradiction.

This proves the assertion. It does not exclude X as the actual root without an outside return. In that case F still has \(p=2d-2\) and at most four bivalents. In particular d and p are bounded by an absolute unevaluated constant via [physical detour divergence for arbitrary terminals](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals). This last observation is not needed for the threshold K.
