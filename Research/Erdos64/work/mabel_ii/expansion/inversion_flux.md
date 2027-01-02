# Explicit truncated-price divergence on complete physical strips

2 January 2027 UTC. We make the stationary argument of [Vivian 841](https://github.com/EvanDashRust/Conjecture-Killers/blob/8e85bca6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-841.md) finite. Two changes are [the four-ear exclusion](inversion_four.md) and choosing one dyadic scale at which an entire long window has no exceptional endpoints. The [two-shift refinement](inversion_log.md) improves the rate to logarithmic. There is no shift-invariant limit or assumption of periodic physical prices. The bound concerns actual longest paths in the graph and does not require a minimality or degree condition.

## 1. Result

Use the [fully matched powered strip](inversion_four.md#3-consecutive-powered-strips) of n positions per rail. In particular the ears are private and avoid the underlying longest path off their ends, all inversion savings are zero, and the host is dyadic-free. Write \(p_i\) for the selected prices. For any real \(A\ge1\) take the following integers:
\[
             B=\lceil128 A\rceil,\quad
             K=\lceil1000 A(B+10)\rceil,\quad
             S_*=2^{K+5},\qquad
             n_*=1000(B+10) S_*^2 .
\]
Then
\[
            \boxed{\displaystyle
              n\ge n_*,\quad S\ge S_*
                       \ \Longrightarrow\ \sum_i\min(p_i,S)> A n .}     \tag{1}
\]
Thus the truncated mean is at least of order \(\sqrt{\ln(2+\min(n,S))}\) for large \(\min(n,S)\). The constants here have not been optimized. For holes and positive headroom see [the robust application](inversion_holes.md).

## 2. Endpoint sets on two copies of the integers

The only blocks are the singleton of any power price and the indicated triples. Call triples and price-one singletons odd, of sizes \(a=3,1\) respectively. All remaining sites are even singletons, of prices \(2q_x\) with \(q_x\) a positive power of two. Use integer rail coordinates from 0 through \(n-1\).

For each odd block with center c put the integer intervals
\[
                  [c-a,c-1]\subset L_o,\qquad
                  [c,c+a-1]\subset R_o ,
\]
taking unions. Between odd blocks of sizes a,b with t intervening sites the actual cycle lengths contain the step-two list
\[
                      [a+b+2t+2,\,3(a+b)+2t-2]_2 .
\]
This uses the two facing turns \(a,a+2,\ldots,3a-2\) and \(b,b+2,\ldots,3b-2\) with the two straight connecting segments. Their interiors are disjoint. These prices are exactly \(2(r-l)\) with l in the earlier left interval and r in the later right interval. In particular \(t\ge(a+b)/2\). For \(a+b=2,4,6\) respectively the smaller t would give a power by direct inspection. Hence consecutive odd centers are at distance at least \(a+b\), so all the displayed intervals are disjoint. If there are o odd sites, \(L_o,R_o\) have cardinality o each. Also \(L_o\cap(R_o-D)\) is empty for any dyadic \(D\ge32\). A difference D forces the right interval to come from a later block, giving a forbidden cycle.

At such a D retain even singletons with \(q_x\le D/4\). Write E for their sites, and set
\[
                       L_e=\{x-q_x:x\in E\},\qquad
                       R_e=\{x+q_x:x\in E\}.
\]
Both maps are injective. For \(x<y\), equal left or right coordinates give a physical cycle of price \(4q_y\) or \(4q_x\), respectively, using these two ears and the two intervening rail segments. These lengths use the equality of the ranks of every singleton on both rails. We have \(L_e\cap(R_e-D)=\varnothing\). Equality of \(x-q_x\) and \(y+q_y-D\) requires \(y>x\), hence gives cycle price \(2D\). No array entry has been treated as a graph vertex in a comparison.

## 3. One clean finite window

Suppose \(\sum_i\min(p_i,S)\le A n\) with the sizes of §1. For the K consecutive powers \(D=2^5,\ldots,2^{K+4}\), write \(h_D\) for the number of sites with \(p_i>D/2\). These are all even singletons. Each site's summed D over those thresholds is at most \(4\min(p_i,S)\). Thus for some such D,
\[
                          h_D\le n/(100(B+10)D).
\]
Use this D and the corresponding E throughout, so \(|E|=n-o-h_D\).

The uncovered positions of \([0,n-1]\) cost at most
\[
\begin{array}{c|c}
\text{union} &\text{number uncovered}\\ \hline
L_o\cup R_o & n+6-2o\\
L_o\cup(R_o-D) & n+6+D-2o\\
L_e\cup(R_e-D)& n+2D-2(n-o-h_D)
\end{array}
\]
since each union is disjoint and the excess range outside the strip is at most the added allowance. Add the last line to each of the preceding ones. The number of positions either uncovered in some row or of high price \(p_i>D/2\) is at most \(12+5D+5h_D\le10D+5h_D\).

There are at least \(n/2\) integer windows \([u,u+(B+10)D)\) inside the strip avoiding all those positions. Indeed at most \((B+10)D(10D+5h_D)\le0.06n\) starting positions are lost in addition to the end margin. Choose one with
\[
   \sum_{x\in [u,u+4D)\ \cup\ [u+BD,u+(B+10)D)}
                      \min(p_x,S)\le20AD.                       \tag{2}
\]
For this, sum the left side over all the clean windows. Any one x occurs for at most \(10D\) different starts, giving total at most \(10DAn\).

## 4. The finite flux contradiction

On our clean window \(R_o\) and \(R_o-D\) have identical indicator functions, by the first two rows of the table. All positions there are tiled by the odd endpoint intervals, left then right, with consecutive centers at distance exactly \(a+b\) for their sizes a,b whenever internal to the window. The centers are the starts of right runs and their sizes the lengths of those runs. The corresponding original odd sites are the a consecutive sites centered there. Thus in the interior, at distance at least ten from the margins and allowing the same margin for shifted positions, both the odd-block pattern and its complement E repeat at shift D. Here every even singleton present has been retained. More explicitly, any indicator of E there is determined by the right-run pattern within five places, since the sizes are at most three.

For integer cuts k let
\[
       V(k)=|\{x\in E:x\le k<x+q_x\}|,\quad
       U(k)=|\{x\in E:x-q_x\le k<x\}|,\quad
                       F(k)=V(k+D)-U(k).
\]
Use the BD successive cuts \(k=u+2D,\ldots,u+(B+2)D-1\). On this range and a further period D on either side,
\[
 F(k)-F(k-1)={\bf1}_E(k+D)+{\bf1}_E(k)
                      -{\bf1}_{R_e-D}(k)-{\bf1}_{L_e}(k)
            =2{\bf1}_E(k)-1.                                    \tag{3}
\]
The last equality uses the third row and the periodic **centers**, not periodicity of the prices.

From any internal odd center c of size a to the next of size b, the \(a+b\) differences in (3), starting at c, are
\[
                   -1\text{ for }j=(a+1)/2,\qquad
                   +1\text{ for }j+l,\qquad
                   -1\text{ for }l=(b-1)/2 .
\]
Their sum is zero. The sum of their partial sums, starting with the first difference, equals \(l^2-j^2\).
Since
\[
                       l^2-j^2=(b^2-a^2)/4-(a+b)/2,
\]
over one period beginning at a center and ending just before its translate, the partial sums sum to \(-D/2\) by telescoping. There is such a center within six sites of the initial cut. Also F is D-periodic on the required interior range by (3) and the zero sum over a period. It follows that the average of F over the BD cuts equals an integer minus \(1/2\), irrespective of the initial phase.

But any \(x\in E\cap[u+4D,u+BD)\) contributes exactly \(q_x\) on each side of the difference defining F summed over those cuts. No x outside the clean window contributes at all, since \(q_x\le D/4\). The other contributions have absolute sum at most \(20AD\) by (2), counting at most \(q_x\le\min(p_x,S)\) per site after cancellation. The absolute average is at most \(20A/B<1/4\), impossible. This proves (1) by a finite argument.
