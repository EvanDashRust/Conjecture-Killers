# A stationary obstruction to linear depth with arbitrary individual movement prices

29 December 2026 UTC. Written extension of the [earlier stationary method](binary_stationary.md). We need only a finite palette of scales, a fresh comparison involving one fixed ordinary donor, and a linear **number** of levels. The largest price of a move may be comparable to the entire root price. A different [weighted height argument](small_moves.md) works for small individual moves without a linear-depth assumption.

## The physical tree

Let N be the [one-defect minimum](terminal_comparison.md). Take actual ordinary bodies below N, with two bivalent terminals and full degree elsewhere. Write \(L_v\) for the genuine positive integer terminal menu at a node v. Suppose we have a full binary tree to depth h (every node above that level splits). Its root has maximum terminal price p. All nodes have minimum at least \(\nu p\), for fixed \(\nu>0\). At each split with children x and y we require
\[
 \begin{split}
 L_v&=(L_x+M_x)\cup(L_y+M_y),\\
 (L_x+L_y+c_v)&\cap\{4,8,16,\ldots\}=\varnothing .
 \end{split}                                                    \tag{1}
\]
Here the move sets M are nonempty, finite and consist of positive integers. These are actual independent lifts along a chosen branch. The fixed integer closing cost \(c_v\ge0\) is at most \(\max M_x+\max M_y\). Require that at every nonplain node at least one of the two moves has consecutive choices. At a plain node \(M_x=M_y=\{2\}\) and \(c_v=4\).

**Claim.** Uniformly in this class as \(p\to\infty\), \(h=o(p)\).

Assume a contrary sequence \(h\ge\delta p\), with fixed \(\delta>0\). It has root orders tending to infinity below N, so \(N=\infty\) in this denial sequence. This is where we get the order license for the fresh comparisons below. At a lone finite N this argument does not grant permission to use arbitrarily many copies.

## A finite palette with unbounded offsets

Take as colors the powers D in \([\nu p/2,2p]\), indexed increasingly and passing to a fixed palette size. All the powers we use are at least four for large p. Record the entire binary indicator of
\[
                       R_v(D)=D-L_v\subset\mathbb Z
\]
per color. Only the color index will remain after taking a limit. Every node has a zero offset for some color. Indeed identify its poles. They are at distance at least three, so the graph stays simple with merger degree four. The forced dyadic opens to a pole path since a cycle using just one old pole is impossible.

At every split we have the exact rules
\[
            R_v=(R_x-M_x)\cup(R_y-M_y),\qquad
                       c_v\notin R_x+R_y                        \tag{2}
\]
for **each** color. The prohibition is the cycle test at \(2D\).

Fix a single actual ordinary donor P below N, for example an early root of the sequence. Its raw menu is L. For each fixed positive integer k and at every node, some color has an offset in
\[
                             1+k(1+L),                          \tag{3}
\]
where k indicates an ordinary k-fold sum. Join the node body and k fresh copies of P in a ring with one unit edge at each joint. Even at \(k=1\) this is simple since the two connector edges have different ends. Every pole is full. All cycles except those making the entire circuit are internal to one body and avoid dyadics. A forced dyadic thus has the claimed offset. Its size lies between \(\nu p\) and \(p+1+k(1+\max L)\), hence belongs to our palette eventually. The threshold in this statement is uniform over vertices at fixed k. There is no single test required to use infinitely many copies.

## Finite mean by sampling a uniform level

Follow fair independent child choices down the h levels. Retain the descendant tree at a uniformly random one of the first h nodes, excluding the terminal level. For each descent the sum of the move maxima is at most p by (1), using the child maxima in turn. Thus the expectation of the average outgoing maximum at the new root is at most \(p/h\le1/\delta\). At any prescribed descendant word of length r the corresponding expectation, ignoring levels beyond the original tree, is at most \(2^r/\delta\). This follows by extending the fair choices r more levels and summing through the available levels. For every fixed r the bottom truncation is seen with probability tending to zero.

All local finite movement sets and closing prices are therefore tight. The integer-offset indicators already have a compact countable product space. Take a joint subsequential limit by diagonal extraction on finite trees and finite offset windows. This gives a random infinite rooted binary tree. Moving to a uniform child preserves its law by telescoping the uniform level average. The chosen move maximum has finite mean by truncation. All local rules above survive almost surely, including (2) at each integer, (3) for each fixed k, and the zero offset at each node. Indeed for a fixed realization of the finite movement sets and closure data, any failure of an individual rule would already be witnessed by finitely many bits. There are countably many tests and positions.

For any node let \(\mathcal U_v\) denote the set of colors with \(R_v\) unbounded above. It is nonempty by (3), since there are only finitely many colors and the minimum of (3) tends to infinity. This is a **nodewise** conclusion from the finite comparisons. An unbounded offset found only along a descending sequence would not suffice.

By (2) every child's unbounded colors belong to the parent's. Equality of the expected sizes at the root and at its fair child therefore gives equality at both children almost surely. A null exceptional event at the root occurs at no finite descendant almost surely, by applying stationarity at each depth and positivity of the probability of each word. Consequently the same nonempty set of colors is present as unbounded above at **every** node.

## Negative tails with the same colors

Continue by a fresh independent fair descent. This process on successive rooted trees with their next choices is stationary. We use Birkhoff's theorem with conditional means on the invariant sigma field, with no ergodicity assumption.

For the fixed number of colors s, no full subtree of depth \(B_s\) can consist only of plain nodes, by [the two-unit induction](binary_frontier.md). This assertion uses only zero-offset colors and (2). To recall why, on a full plain tree to an even frontier, pass to a cone where the set of available frontier colors stays constant over the top three quarters, by descending when it shrinks and retaining at least a quarter of the distance each time. A color at an even node near the top cannot belong to that set. In fact, if the node is \(2t\) above the frontier, propagate its zero offset down t edges by (2), obtaining offset \(2t\), and one more edge to \(2t+2\). From the opposite child lift that frontier color over \(t-1\) moves, obtaining \(-2t+2\). Their sum is four, forbidden. This removes a color on the upper even levels, giving the cited induction, with \(B_0=0,\ B_i=4^i(4B_{i-1}+16)\).

Hence the fair descent uses a move with a unit pair at positive lower frequency almost surely. In each successive block of \(B_s+1\) trials the conditional success probability is at least \(2^{-(B_s+1)}\), since there is a reachable nonplain node with such a move. Apply the strong law for bounded martingale differences to the block indicators. Equivalently one can use the elementary exponential lower-tail bound for these successive trials by conditional expectation. In each menu with a unit pair choose the lower price of a pair as baseline, and otherwise choose its minimum. If \(S_j\) is the cumulative baseline and \(T_j\) counts the moves offering a pair, almost surely
\[
                   S_j/j\to m\in[1,\infty),\qquad
                   T_j/j\to a>0 .
\]
The first assertion uses finiteness of the expected maximum. Every sum \(S_j+[0,T_j]\) can be used on that descent.

Fix the least color in the common set \(\mathcal U\). It is invariant along the descent. For some almost surely finite integer K there is a positive limiting frequency of levels j with an offset \(r_j\in[-K,K]\) of this very color. Indeed the indicators of this test for fixed K increase to one pointwise, hence their conditional means increase to one almost surely. Use the ergodic theorem for these countably many tests. Consecutive such levels \(j,j'\) satisfy \(j'/j\to1\), since their counting function has a positive limiting slope.

By the lift in (2), the root offset set of that color contains
\[
                   [\,r_j-S_j-T_j,\ r_j-S_j\,]
\]
at every such level. These integer intervals contain a whole negative tail. Their endpoints divided by j tend to \(-(m+a)\) and \(-m\), so adjacent intervals in the list eventually overlap and both endpoints tend to minus infinity.

Having this negative tail is a property of the rooted tree, since its offset indicators are part of the data. The almost-sure conclusion from the sampled further ray therefore holds at the root itself and by stationarity at both children. At the left child take its negative tail and at the right child arbitrarily large positive offsets in the **same color**. Two can be chosen to sum to the finite closure cost, contrary to (2). This proves the claim.

The proof is about the integer offsets of one passage at a time and the two distinct sibling pieces in (1). No random choice has to reproduce a distinguished passage ray. No limiting power is used as an actual target. Only the forbidden equality of two finite integer offsets is brought through the limit. The finite-mean step is justified by the number of levels relative to p, so the same reasoning alone need not apply to slow depths and unbounded individual costs.
