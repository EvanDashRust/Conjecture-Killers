# A renewed bank with a positive fraction of maximum price left above it

2 January 2027 UTC. This is the application of [EarlyBank](EarlyBank.md) to [V991](https://github.com/EvanDashRust/Conjecture-Killers/blob/bd9b4a24d25172055cf9474c73779380710e1915/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-991.md). Use its own written uniform dependencies. There is no condition that the terminal maxima be polynomial in the number of vertices.

## 1. Every extreme slot gives the clearance

Fix a positive integer W. Let U be a true q-free ordinary two-contact slot with full through completion in the strict comparison range. Write d,P for its minimum and maximum. Allow the true terminal leads. Take \(P\to\infty,\ d=o(P)\). Then its genuine through menu contains an interval \([l,u]\) of width W with
\[
                            u\le (1-\delta)P,\qquad
                                   \delta=1/5000 .             \tag{1}
\]
Use the actual chain of nonbridge blocks and fixed bridges as in V980. Each through path visits the same blocks and the prices add independently. Each nonbridge has bivalent ports and full other degrees by strict comparison. The number of blocks and bridges together is at most d, since each contributes a positive price. Thus a largest-block maximum tends to infinity. Apply EarlyBank §1 in such a block, fix every other block at its minimum and include the real bridges and leads. The upper price is at most \(d+(1-1/2000)P\), giving (1). This proof uses only that one block maximum grows, without needing its dominance in the whole sum.

## 2. Orientation and actual clearance

Use any two genuine extreme spokes i,j meeting only at x, with distinct other ends joined by a genuine core path of length c. Its open part misses both spokes and x. Use the setting of V991 with \(d_i,d_j\ge\lambda D,\ c\le M D\), fixed \(\lambda,M>0\), \(D\to\infty\), and \(P_k/d_k\to\infty\) at both spokes. Orient by \(P_i\ge P_j\). Apply §1 to j and append the fixed connector to get the exterior interval \([l',u']=[l+c,u+c]\) on i. Set T to the least dyadic at or above \(d_i+l'\). Then
\[
              d_i+u'<T<2(d_i+l'),\qquad
                    T-u'-1=a\ge d_i .
\]
All these comparisons use independent physical choices on i and j. In particular
\[
 \begin{split}
       P_i+u'-T
         &>P_i-2d_i-c-l+W\\
         &\ge \delta P_i-2d_i-c+2W
                  \ge \delta P_i/2+2W
 \end{split}
\]
eventually. Therefore \(P_i+l'>T\) and
\[
           b=T-l'+1,\qquad b-a=W+2,\qquad
                 \boxed{\quad P_i-b\ge \delta P_i/2\quad} .     \tag{2}
\]
The entire integer range from \(a+1\) through \(b-1\) is missing. There are true prices on both sides. In the reverse orientation a similar conclusion with \(\delta/4\) in (2) holds if \(P_i\le(1+\delta/2)P_j\), using the same inequality with the roles reversed. Those are separate choices of bank.

Thus V991's nonrenewal branch is excluded. Pairing from that pass may be performed on the same family of extreme arms. No quantitative uniformity for growing W has been inferred. Rather, for every requested fixed W choose the needed comparison thresholds before D. Along an unbounded family one can let W tend to infinity sufficiently slowly by diagonalization. No iterate is entitled to a fresh unbounded D unless its own hypotheses are established.

## 3. What a surviving pair still owes

Let \(H_i\) be the largest minimum price through a vertex of i, using its actual terminal pair. If \(H_i>a\), some site is outside the low hull and its full outside component has first adjusted price at least b. Its deficit above a is at least \(W+2\). It might have large adjusted excesses on disjoint pairs, instead of the complete star. If \(H_i\le a\), every vertex is already covered and the power gap can lie entirely inside that hull. In this latter case necessarily
\[
              H_i\le a<2d_i+c+l-W\le 2d_i+c+(1-\delta)P_j-2W .
\]
This holds separately for **every** legal partner and connector used in the argument. In particular when \(P_j=o(P_i)\) the whole i body then has through-site prices \(o(P_i)\) despite its actual maximum \(P_i\). The rank or degrees of that low carrier have not been controlled by this upper bound.

## 4. Position in the archive

At [V996](https://github.com/EvanDashRust/Conjecture-Killers/blob/890005e2d1f9e6582e21fb5c9e866ebca660a859/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-996.md) the price normalization instead uses Mabel's guarded short deletion and the fixed-power separation from the host order. The above implication uses the uniform logical and stationary inputs of PriceAccess and EarlyBank. The earlier stronger [Astra result, including its serial form](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/cheap_consecutive_prices.md) would replace (1) by \(u=o(P)\) if used with all its own uniform comparisons. We have not used its limiting inference in (2). Neither input resolves the general absence of a high owner.
