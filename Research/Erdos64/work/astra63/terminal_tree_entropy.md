# Uniform access to terminal leaves in a tree

29 December 2026 UTC. Written argument. Even on a very unbalanced rooted tree there is a bounded-distance supply of exits when the tree edges are bare. The terminal arms may have arbitrarily high prices. A quantitative variant allows a bounded total width on every tree ray. The argument works for a fixed finite labeled pattern satisfying the indicated inter-arm tests. In the limiting application these tests are used on each finite pattern, with the original label names retained for replication.

## Hypotheses

In a finite rooted tree every nonleaf has at least two children, except that unary sites are allowed provided two of them cannot be joined by a two-step path. The root can be exempted from this latter condition. All tree edges are bare or have chosen intervals \([l,2l+1]\). The sum of their widths on any root-to-leaf path is at most \(T\ge0\). At each leaf give a terminal arm, possibly varying its destination label with its price. The arm offers an independent interval \([a,u]\) of positive integers with
\[
                      u-a\ge3,\qquad 2a-u\le B
\]
for a fixed \(B\ge2\). Between two different leaves the arm costs and entire intervening tree path must avoid the dyadics for every independent choice. We do not need to use any direct unary arm in these tests.

**Claim.** The least root-to-leaf distance in logical edges satisfies
\[
                         d\le C_B(1+T)^5 .                        \tag{1}
\]
This applies again with any descendant subtree. In the bare case \(T=0\) there is no dependence on the total size or height, or the terminal arm costs.

In the application an actual bounded leaf block with its spokes provides such a terminal menu at its joint. If a used spoke or block edge is active, use a simple passage through it from the joint to a label. An active physical slot cannot offer \([1,3]\), since the direct edge and the three-edge alternative would form a square. Thus its interval width is at least three. The signed cost of the arm is bounded by its logical order. An active block edge lies on a path from the joint to a chosen interior contact by 2-connectivity.

If all block and spoke edges are bare, fold the distinct labels to a common site. No interior vertex has two label contacts, and direct joint spokes are omitted. The fold is simple. Its cycles are the old internal cycles or one of the tested inter-arm paths with both spokes. Here the graph is entirely bare, so the tests are on every edge choice. Every physical site except the joint and the new site is full, the joint has two incidences in the repeated type, and the new site has at least two by the three-neighbor condition. The order is strictly below the original failed body and below \(N\) since this is a bounded repeated block. By the one-defect minimum the new site is bivalent, and the smaller-order block-chain comparison supplies a raw interval \([a,2a+3]\). Its prices lift to joint-to-label paths in the original block, possibly using different labels for different prices. This uses genuine physical minimality only for the all-bare blocks. Unary vertices that are themselves armed have the required two-step exclusion.

## Random descent

Follow a uniformly chosen child at each step until a leaf. At a fixed family of target leaves and a prefix ending at a branching vertex, suppose some one power \(P\ge2\) is available from this vertex downward to every target leaf extending that prefix, counting the final arm. There can be at most one possible next child toward those target leaves. Otherwise two independent continuations give price \(2P\). Call this a forced branch. If every successful trajectory has at least \(j\) forced branches its probability is at most \(2^{-j}\). Indeed the alternative process choosing uniformly only among children leading to a target leaf multiplies the probability of each successful trajectory by at least \(2^j\).

We may suppose \(d\ge C(1+B+T)^5\) with \(C\) arbitrarily large, aiming for a contradiction. Write \(n\) for a leaf depth and \(L\) for the sum of the tree lows and its arm low. Then
\[
                         n+a\le L\le n+T+a .
\]

## Small terminal prices

Group leaves with \(a\le L^{1/5}\) by their exact \(L\) and the exact total tree width \(t\in[0,T]\). Retain only the first four arm prices. At a given prefix the residual interval available from the current vertex to every target leaf extending it has endpoints
\[
                  L-l_{\rm pre},\qquad L+t+3-u_{\rm pre},
\]
where \(l_{\rm pre},u_{\rm pre}\) are the prefix low and upper. Thus the power test at that prefix is uniform over the target leaves.

Follow a successful trajectory backwards from the leaf. At logical distance \(i\) from the leaf write \([l_i,u_i]\) for that residual interval and \(w_i=u_i-l_i\). It starts with \(w_0=3\), ends with \(w_n=t+3\), and the widths never decrease. Test every power
\[
                           32 L^{1/5}\le P\le L/2.
\]
By taking \(C\) large, \(t+3\le 2L^{1/5}\), and \(u_0\le L^{1/5}+3\). In particular different tested powers cannot occur at the same vertex.

Most powers occur at four or more consecutive positions. For a power with fewer than four, let \(i\) be the first index with \(u_i\ge P\). Then \(u_{i-1}<P\) while \(l_{i+3}>P\). The four steps from \(i-1\) through \(i+3\) exist since the final low is \(L\) and at most \(4+t\) low length can occur on four steps. The low length of these steps is at least \(w_{i-1}+2\), and their width increase is at least that length minus four. Consequently
\[
                      w_{i+3}-2\ \ge\ 2(w_{i-1}-2).
\]
These four-step portions for different missed powers are edge-disjoint. Their upper-end increases are at most \(4+2t\), smaller than the separation of successive tested powers. Since \(w_0-2=1\), at most \(\log_2(t+1)\) powers are missed.

Each remaining power gives four consecutive vertices, none the root since its low exceeds all the tested powers. At least two of these vertices branch by the two-step condition on unary sites. There are at least \((4/5)\log_2 L-O(1)\) tested powers. Hence the probability of this group is
\[
                          O((t+1)^2 L^{-8/5}).
\]
Summing over all \(t\le T,\ L\ge d\) gives \(O((T+1)^3 d^{-3/5})\), arbitrarily small for large \(C\).

## Large terminal prices

Group the remaining leaves by their depth \(n\) and exact arm low \(a\). There are only \(O(n)\) such arm lows at each depth, even if some are enormous. To see this take a largest one \(A\). For \(A\le4n\) the count is immediate. Otherwise compare its leaf with each other leaf of that depth. The two arms and bare or active tree path have lower at most \(A+a+2n+2T\) and upper at least \(2A+2a-2B\). Their preceding power \(P\) therefore satisfies
\[
                  A+a-B<P<A+a+2n+2T .
\]
There are only a bounded number of powers between \(A-B\) and \(2A+2n+2T\), and for each the possible \(a\)'s lie in an interval of length \(2n+2T+B\).

Now \(a>n^{1/5}\). Put \(r=\lfloor n^{1/5}/10\rfloor\), so \(r\gg T+B\) by choice of \(C\). Choose the least power \(P\ge a+2r\). At any logical distance \(i\) up from the terminal in the range
\[
      \max(1,P-2a+B)\le i\le\min(n-1,P-a-T)
\]
the residual menu contains \(P\). Indeed its lower is at most \(a+i+T\) and its upper at least \(2a-B+i\). The range contains at least \(r\) consecutive positions. This is immediate for lower endpoint one. Otherwise the lower is below \(4r+B\) since \(P<2(a+2r)\), while the upper is at least \(\min(n-1,a-B-T)\). Thus at least \(2\lfloor r/4\rfloor\) branches are forced. The total remaining probability is bounded by
\[
                O\left(\sum_{n\ge d} n\,2^{-2\lfloor\lfloor n^{1/5}/10\rfloor/4\rfloor}\right),
\]
which tends to zero. The two probability bounds cannot sum to one. This proves (1).

## Consequence for the tree path test

When a bare parent path has a side branch of this kind at a site, the nearest leaf in that side gives a logical exit of length at most \(1+C_B(1+T)^5+B\). The price need not be bounded. A direct marked site supplies its own exit. In a rooted tree the path between two leaf joints consists of two descending portions, so every interior vertex except possibly their meeting site either has a descending side branch or is unary. Thus a fixed \(T\) supplies the exit mesh of [moving label stations](moving_label_stations.md). This proof does not require the tree to be balanced. An arbitrary tree in the original graph may have missing incidences at other sites. It must first satisfy the stated branching and arm hypotheses.
