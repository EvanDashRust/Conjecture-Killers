# Pruning high-width names before the terminal tree test

29 December 2026 UTC. Written refinement of [terminal tree entropy](terminal_tree_entropy.md). This removes a large cumulative-width hypothesis on exceptional branches. It counts distinct names in those branches, even when their number of occurrences is unbounded.

Use a finite rooted tree with bounded activated leaf blocks as in that note. Nonleaves branch into at least two children, or have one child and one direct marked incidence to a label. In every descendant subtree suppose some label carried by its leaves or unary marks occurs at most twice among these sites. Count all names on a leaf block. In the real application this follows by taking the full descendant subtree with its label spokes. A unary nonroot keeps its two tree edges plus its spoke, each leaf has its block plus its parent edge, and only the root can have just two incidences. If every label occurred at three or more sites, full physical restoration would contradict \(N\). The comparison uses no identification of different labels. We count contacts at distinct sites, which suffice for the degree test.

At each leaf fix an interval of arm prices of width at least three and signed cost at most a fixed \(B\), as in [the terminal hypothesis](terminal_tree_entropy.md#hypotheses). Arm choices may have different final labels. Assume the inter-arm tests on these routes and that no two unary marks are joined by a two-step path. All paths below count logical edges unless a price is specified.

## A short arm of appreciable width

In a descendant subtree using only \(d\) different names, take the random downward path with uniform choices of a child until reaching a leaf. There is an arm from the subtree root, following one such path and the terminal offer, of logical length at most \(C_B(d+1)\), lower price \(a\) and width \(w\) satisfying
\[
                w\ge c_B a^{1/8},\qquad w\ge3,\qquad
                a-w\le C_B(d+1).                                \tag{1}
\]
The last bound follows from length, since each tree edge costs at most one in signed cost.

For the length, at each stage choose a name occurring at most twice in the current descendant subtree. In six further steps, if the path has not ended, the probability that the new subtree still contains this name is at most \(1/2\). Each of its at most two sites determines a prefix of six steps if it lies deep enough, with at least two branching choices by the unary restriction. The number of names in the current subtree, counted as zero after termination, thus drops in expectation by at least \(1/2\) at every surviving stage. Summing over stages gives mean depth at most \(12d\). At least three quarters of the probability lies at depth at most \(48d\).

For the width use the power-test argument of [small terminal prices](terminal_tree_entropy.md#small-terminal-prices), grouping trajectories by their exact **total** lower \(L\) and width \(W\), retaining the full terminal interval here. In the groups with \(W<L^{1/8}\) and \(L\) sufficiently large the terminal low is at most \(B+W\). At a fixed prefix the residual interval is determined by \(L,W\) and the prefix intervals. Its starting width at the leaf is at least three. As before, powers between \(32L^{1/5}\) and \(L/2\) with fewer than four consecutive hits each at least double the value of width minus two over disjoint steps. The upper-end increases over four steps are at most \(4+2W\). The resulting probability bound is \(O_B(W^2 L^{-8/5})\). Summing over \(W<L^{1/8}\) gives \(O_B(L^{-49/40})\). This is summable, so after lowering the constant \(c_B>0\) fewer than one quarter of trajectories have \(W<c_B L^{1/8}\). The depth and width events therefore have a common outcome.

## The pruned estimate

Set aside \(d\) names, including all names on unary marks. Suppose that every root-to-leaf tree path ending at a block with at least one remaining name has total tree width at most \(T\). This condition is on the tree edges alone. Then the root has an exit at logical distance
\[
                   O_B\bigl(1+d+(1+T)^{60}\bigr),                \tag{2}
\]
with the same conclusion from any descendant.

If no remaining name occurs, use (1). Otherwise stop at the original leaves or at the first vertex with a child subtree entirely on the set-aside names. At this latter kind of stop choose an arm in that child by (1), prepending its parent edge. This preserves a bound \(w\ge c'_B a^{1/8}\) at the new lower \(a\). Indeed either the prepended edge contributes at most half the new low, or it is a large active edge and contributes width at least its own low. A bare unit can be absorbed by adjusting the constant. The new signed cost is at most \(C'_B(d+1)\), and the width is still at least three. The original leaf offers satisfy the same bounds. Arms at different stops are private to their descendant subtrees, and their tests follow from the old pair tests.

Every path to a stop has a remaining-name extension, so every path in the truncated tree has root-to-site width at most \(T\). Its internal vertices keep the original children. We show its minimum depth cannot exceed a sufficiently large constant times \(1+d+(1+T)^{60}\). Suppose otherwise and write \(n\) for a stopping depth, \(L\) for a total low and \(a\) for the stopping arm low. We have \(n+a\le L\le n+a+T\).

If \(a\le L^{1/5}\), use just the first four arm prices. The [small-price calculation](terminal_tree_entropy.md#small-terminal-prices) gives total probability \(O((T+1)^3 n_{\min}^{-3/5})\) for this case, where \(n_{\min}\) is the assumed minimum depth.

Otherwise group by \(n,a\). At a fixed \(n\) there are \(O_B(n)\) possible lows. The largest-low comparison in the [large-price calculation](terminal_tree_entropy.md#large-terminal-prices) applies with signed cost at most \(C'_B(d+1)\ll n\), using \(A+a-C'_B(d+1)<P<A+a+2n+2T\). For each group we find many consecutive residual depths \(i\) at which a common power \(P\) is available. It suffices that
\[
             1\le i<n,\qquad P-a-w\le i\le P-a-T
\]
using a uniform lower bound on the arm width \(w\) in the group.

* For \(a\le n/4\), take \(r=\lfloor c'_B n^{1/40}/10\rfloor\), reducing \(c'_B\) to at most one. Then \(w\ge 10r\), \(r\gg T\), and the least power \(P\ge a+2r\) satisfies \(P<2a+4r\). At least \(r\) consecutive positions work.
* For \(a>n/4\), take \(r=\lfloor n/100\rfloor\) and the least power \(P\ge a+2r\). Now \(P-a-w\le P-2a+C'_B(d+1)<4r+C'_B(d+1)\). When this lower endpoint exceeds one, the upper bound is at least \(a-C'_B(d+1)-T\). There are again at least \(r\) positions after restriction to \([1,n-1]\).

The forced-branch probability in these groups is at most \(\exp(-\Omega_B(n^{1/40}))\), summable even after the \(O_B(n)\) possible lows. This gives a contradiction as in the original tree test. Adding back the selected arm length \(O_B(d+1)\) proves (2). The exponent 60 is only a convenient choice, with no optimization intended.
