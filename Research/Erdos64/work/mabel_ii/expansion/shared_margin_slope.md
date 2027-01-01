# From a transport bound to a computable ordinary slope

1 January 2027 UTC. This joins the [finite excess recurrence](shared_margin_width.md) and the [finite-depth stationary test](shared_margin_stationary.md) by **one selection inside a given physical graph**. Given the integer a for (B) in the former note and the bound \(D_0\) for a positive preliminary gauge in the latter, this gives a terminating prescription for a rational ordinary slope. Its intended domain is strict order below N. All the listed physical, arithmetic and stationary inputs of those notes are retained. A separate [single-step proof search](shared_margin_transport.md) addresses computability of a. No numerical value of a, of the slope or of a counterexample ceiling is claimed here.

## 1. Bounding the finite labels

At a physical split as in [ordinary margin](../../astra63/ordinary_margin.md#the-split-and-its-prices), use its notation \(A_i,m_i,b_i,e_i=b_i-2m_i+2\) for added menus, their extrema and move errors. Write \(E=e_1+e_2\). The same notation is used in [the numerical search](shared_margin_stationary.md#1-numerical-inputs). Set
\[
                 C=10^5(a+1)^2 .
\]
Each move admits a choice
\[
               c_i+\sum_j(1+\mathcal L(F_j))\subseteq A_i,
               \qquad |c_i|\le C(1+E)                            \tag{1}
\]
using **individual ordinary nonbridge blocks** \(F_j\) of actual pieces. This does not require controlling the orders of the whole connectors.

Here are explicit bounds for the [factorization](../../astra63/ordinary_margin.md#factoring-a-connector-through-ordinary-poles).

* On the selected wire the k extra blocks, beyond its chosen large block, pay at least \(2k\) in \(e_i\), since there are at most k bridges on that wire after trimming its leads. Taking their translated menus costs at most k in the correction.
* On a side with three distinct named sites the two route chains around the median of the block tree have total excess at least \(2k-2\) if they contain k nonbridge blocks. The median turn if present has nonnegative excess, and its charge \(P_i-2d_i\) is at most the side charge plus two. Thus \(k\le(E+2)/2\) on either prescribed route. The number of bridges in the chains is at most \(k+2\), and the actual join costs at most one. With a repeated contact or a contact at the terminal the same estimates with an additional two fixed edges suffice by stripping the possible leaves, including the trivial connector at coincidence.
* At a genuine median block J use [gauge turn](../../astra63/gauge_turn.md). Its parameter \(W\le E+3\). In the disjoint case its sum of private surpluses, integer errors, final \((\gamma_f-1)_+\) and twice the short slacks is at most \(2W\). From (B) the matching and active movements and bare movers cost at most \(100(a+1)^2(W+1)\) in total. The nonbare private pieces on one prescribed route have at most W nonbridge blocks in all and at most \(2W\) bridges counting both leads. Use those block gauges and the actual remaining edges. In the common-mark cases the two initial legs in the cited orders cost at most \(2W\) apiece. Thus \(m=p+q+\epsilon\le 5W\) in the one-common-mark notation and the remaining core path costs at most \(11W\). Each used arm has surplus at most \(11W\) by the two corresponding estimates (1) there. With both marks shared the direct arms alone suffice and have surplus at most W. In all cases a correction \(200(a+1)^2(W+1)\) suffices per prescribed turn. No formal terminal edge is used in an offered menu.

Together these give (1). All parts of the offered sum vary independently on the actual route. The width now follows from (1) alone using the ordinary bounded-excess theorem. Indeed
\[
       e_i\ge2-c_i+\sum_j(q_j-1),\qquad
                    q_j=\max\mathcal L(F_j)-2\min\mathcal L(F_j).
\]
Set \(Q=(C+2)(1+E)\), \(W_*(Q)=\max_{3\le x\le Q}(2U_a(x)+x)\), with \(U_a\) from [the recurrence](shared_margin_width.md#6-choosing-the-first-dyadic-gap). The number of terms and every \(q_j\) are at most Q, so
\[
        m_i\le C(1+E)+Q(W_*(Q)+1),\qquad b_i=2m_i-2+e_i .
\]
The closure maximum and one offset in either color at a split are at most twice \(\max_i b_i\) in absolute value when the four comparisons use the same two powers. This follows from the first-hit bound between contacts and lifting the very same wire passage to the parent. Thus one may use the nondecreasing integer function
\[
                 H(E)=10\{C(1+E)+Q(W_*(Q)+1)+E+1\}.             \tag{2}
\]

Run [the stationary search](shared_margin_stationary.md#3-search-given-h) with \(H,C,D_0\), obtaining depth D. Define
\[
 \begin{split}
 E_*&=4(D+1)+4,\quad B_*=H(E_*)+C(1+E_*),\\
 Z&=D\max\{D_0,\,B_*\, 2\cdot 3^{4B_*^2+1}\}.
 \end{split}
\]
This pays every whole list of auxiliary graphs needed by that finite search. It also bounds the prices of their translated sums, since a translated simple path in a pole has price at most its order. The empty list has price zero. The bound \(D_0\) may be taken from [the support construction](shared_margin_stationary.md#4-physical-alphabet-and-actual-orders), using the separately established effective embedded-loss procedure.

## 2. Constants chosen before the graph

For an adjusted slope \(\lambda=2+\delta\) write \(w=b-\lambda d\) at a block. Set
\[
 \begin{split}
 T_0&=59/20,\qquad W=3+3(D+3),\\
 R&=10^4(a+1)^2(W+4),\qquad P=10^8 R^8,\qquad L=100P,\\
 b_0&=1+\max_{3\le x\le 2L}\{2U_a(x)+x\},\qquad
 K=100P(b_0+1),\\
 M&=10^5(D+4)(a+1)^2(K+Z+b_0+1),\qquad
 \omega=1/M .
 \end{split}                                                    \tag{3}
\]
All these are independent of the order of the graph and of the first witness cutoff. We prove the block slope \(\omega\).

Suppose a physical full block X below N has \(q/d<\omega\). Every block discussed from here on is a literal subgraph of X. Among **all** such full blocks with maximum \(b_0\le b\le b(X)\), minimize
\[
                             \frac{q-L}{b-T_0}.
\]
This is a nonempty finite comparison since \(q(X)\ge3\) forces \(d(X)>3M\). All candidates have \(q>2L\) by (3), so the minimum is positive. For a minimizer Y with maximum B put
\[
             \mu=\frac{q(Y)-T_0}{B-T_0},\quad
             \lambda=\frac2{1-\mu},\quad \delta=\lambda-2.
\]
Then \(0<\mu<\omega\), since the minimum is less than \(\omega/2\) by X and \(\mu\) is less than twice that minimum. In particular \(B>M,\ \delta<4/M\). The root Y has \(w=T_0\). Every literal block of maximum \(b\le B\) has \(w\ge T_0\). For \(b<b_0\) use \(q\ge3,\ \mu b_0\le(3-T_0)/2\). Otherwise use [the comparison identity](../../astra63/scale_selection.md#proof)
\[
  (1-\mu)(w-T_0)\ge (L-T_0)\left(1-\frac{b-T_0}{B-T_0}\right).
\]
In particular every block with \(b\le B\) and \(w\le P\) is either small (\(b<b_0\)) or large (\(b>7B/8\)). Throughout, a private block maximum extends to the current traversal, so it does not exceed B. This selection retains the same physical order guard even when a maximizing path omits most of the vertices of X.

## 3. One large pair with finite bounds

At every large block of adjusted excess at most W the [one-growing-pair calculation](../../astra63/ordinary_margin.md#a-single-pair-of-growing-transits) has the following finite form. Every private nonbridge block has \(w\le P\). At most P such blocks occur. The distances of two members of any stage differ by at most P. For every choice of one member of each stage, the difference between the parent distance and the sum of the distances of all chosen nonbridge blocks is at most P in absolute value.

We give details of the deliberately coarse constants. Write \(\sigma=B'-\lambda m+1\) on an entire private transit with extrema \(m,B'\). For k nonbridge blocks,
\[
             \sigma\ge\sum_{j=1}^k(w_j-1-\delta)-\delta .
\]
When \(k\ge1\) this is at least \(1.8k\), and a bare edge costs \(-\delta\). In the disjoint-mark case let S be the sum of these nonbare surpluses, all integer errors, \((\gamma_f-1)_+\) and \(\lambda\Lambda\), where \(\Lambda\) is the total short slack. Denote by \(L'\) the left movement cost L of (B). The [end calculation](../../astra63/pole_transport.md#consequence-for-a-proposed-multiplicative-induction) gives
\[
       S\le 2W+2+\delta(L'+4),\qquad
       L'\le 5(a+1)^2(1+S).
\]
For the latter use the initial zero potential, the final upper bound \(1.1\gamma_f\), and the number of nonbare movers at most S. Our choice of M gives \(S\le 5(W+2)\) and \(L'\le R\). Thus the number of private blocks and each \(w_j\) are below R. The reverse \(\gamma\) and forward \(\theta\) bounds of [the numerical size check](shared_margin_width.md#2-physical-verification-of-the-relations) apply verbatim with this R, because the step updates and g labels have not changed. They give minimum discrepancy at most \(3\cdot10^4R^3\) in a pair and a total error at most \(10^6R^4\) in replacing d by the sum of the selected nonbridge minima. Here one keeps even the small pairs.

In the common-mark notation each \(z_{ij}\) is at least \(-(W+3)\) since the route upper bound is \(\lambda z_{ij}+w+2-\sigma_i-\sigma_j\), with \(\sigma\ge-\delta\). Each diagonal is nonpositive. When there is just one common mark let \(p,r,m\) be the opposite z quantities as in [the one-pair argument](../../astra63/ordinary_margin.md#a-single-pair-of-growing-transits). The final legs in the two orders total at least \(2m\), the initial ones at least \(p+r\), and the total upper bound is \(\lambda(p+r)+2(W+3)\). As \(p+r\le m\), \((3-\lambda)m\le2(W+3)\). This bounds all z values in absolute value by \(10(W+3)\), and all surpluses by \(40(W+3)\). With two common marks use equality of the two matching sums and the nonpositive diagonal estimates. In both cases the two arms on each side have bounded minimum discrepancy by subtracting z values, and the two route costs differ from d by these same bounds, allowing for their bridges. If terminal deletion disconnects the block, the two members of its sole stage have minima at least d, maxima at most b and surplus at least \(-\delta\). The claimed coarse estimates follow here as well.

Since the parent has \(b>7B/8,\ w\le W\), its distance exceeds \(B/3\). If there were no large private block the distance would be at most \(P(1+b_0)\), impossible. A large block has distance at least \((7B/8-P)/\lambda>B/3\), so its mate has a large block too by the discrepancy bound and bridge count. Here 'mate' means the other member of the same stage. No single member can hold two large blocks, and there cannot be two stages with large blocks, by simultaneously taking the selected maxima on an actual terminal path. Thus there is exactly one such pair, and one large child \(X_i\) on either member.

For each child, the parent distance exceeds the child distance by at most \(P(1+b_0)\), since all other selected blocks are small. Consequently
\[
           \max A_i\le b-b(X_i)\le W+\lambda P(1+b_0)\le K .      \tag{4}
\]
The menus here are exactly those of §1, including all additional blocks and joins. Both child wires have large distances, so normalization, comparisons, closure and independent lifts are available as in [the main argument](shared_margin.md#6-dropping-the-root-pays-for-every-stationary-gauge).

## 4. A forbidden finite tree

From Y construct this split through depth \(D+2\). The child inequality
\[
       w_{\rm child}\le w_{\rm parent}+2-e_i+\delta\min A_i
\]
and (4) give \(w_{\rm child}\le w_{\rm parent}+3\). Hence every required block has \(w\le W\), covering also the extra levels for terminal comparisons. Along each path of \(j\le D+2\) moves from Y,
\[
            \sum e_i\le2j+j\delta K<2j+1 .
\]
The charges are integers, so \(\sum e_i\le2j\). After discarding the original root all descents in the first child's subtree have the budget \(2j+2\) of the numerical search.

All prices in the four tests throughout the relevant levels, and in all the gauge tests needed below, are in \([.35B,1.1B]\). Indeed the actual terminal minimum at a large block is at least \((7B/8-P)/\lambda>.4B\), the maximum is at most B, and the four comparison shifts on either side cost at most \(2K\) in absolute value. A gauge adds at most \(1+Z\). These losses fit by (3) and \(B>M\). The interval has ratio less than four. Opposite comparisons at any split force different powers, so there are exactly two common possibilities, say \(p,2p\). Lifting the actual passages back to the parent gives one local offset of either color with the bound of §1. Child choices lift independently and the physical sibling closure gives the exclusion in [the numerical data](shared_margin_stationary.md#1-numerical-inputs). Each nonsingleton side or extra nonbridge block gives a consecutive move as in [ordinary margin](../../astra63/ordinary_margin.md#passing-to-stationary-cancellation). Three successive complete levels with only singletons are impossible by the same two-power [exact matching](../../astra63/binary_poles.md#the-constant-case-costs-at-most-two-levels).

Take the tree of depth D beginning at the first child of Y. Every required list for (T') in this tree costs at most Z actual vertices by §1 and the path budgets. The second child of Y alone has order greater than \(7B/8>Z\) and is disjoint from that whole subtree. Thus at every node in the subtree, including its leaves, joining the current pole cyclically with any such auxiliary list by one edge per seam gives a simple all-full comparison of order at most \(|Y|<N\). An empty list uses the legal terminal edge. Any forced dyadic uses every seam. Its power is one of the common two by the preceding range. This gives exactly (T') for all the numerical tests through depth D, including choices referring to earlier move labels. The test uses fresh disjoint copies even when their original representatives overlap in X.

The resulting finite tree passes the round D that certified emptiness, a contradiction. Therefore \(b\ge(2+\omega)d\) on all actual full blocks below N. The bridge interpolation in [the ordinary proof](shared_margin.md#7-connected-poles-and-charged-prices) supplies slope \(\omega/4\) on connected full poles there. This is a relative algorithm in the stated inputs. Its proof uses neither a comparison with a graph above N nor an order-dependent choice such as a slope of \(3/N\).

[Exact arithmetic checks](shared_margin_slope_check.py) and [receipt](shared_margin_slope_check.txt) test 1,200 parameter and 1,200 translation rows. They verify finite implications with supplied upper bounds, without evaluating the stationary search, iterated threshold or transport constant.
