# Quantitative donor entropy for one or two ordered rails

30 December 2026 UTC. Written refinement of [donor colors](donor_color_entropy.md) for a single arithmetic clock with no lost cells. The estimates retain the dependence on the fractional switch radius and on the number of occupied sites inside the clock range.

## 1. Clock hypothesis and estimates

There are \(n\ge1\) sites in order with strictly increasing integer coordinates \(z_i\) in an interval of L consecutive integers. Write \(U\ge1\), and fix a phase bit \(\pi_i\) at each site. At i there is an actual arm price set \(A_i\), consisting of the independent choices on a fixed path of at most g logical steps with whole genuine slots. Let p bound all their true maxima. Use a fixed ordinary donor of order v when there are nonbare slots. The comparisons are those in [the individual order test](donor_color_entropy.md#2-the-scale-tests), for the scales below through L. They hold automatically along an unbounded denial strictly below the one-defect order N.

For every \(i<j\), set \(d=z_j-z_i\). Require that
\[
      A_i+A_j+\{b\in\mathbb Z:\ |b-d|\le d/U,\quad
                            b\equiv\pi_i+\pi_j\bmod2\}           \tag{1}
\]
miss dyadics. A genuine cycle for each choice suffices. On one switch path use its midpoint axis and lower phase. For two disjoint rails use midpoint coordinates X on the first and nondecreasing physical coordinates Y on the second. Ties on Y are allowed. Then \(z_i=X_i+Y_i\); add the Y-coordinate parity to the first-rail lower phase. The price radius available on the first rail alone must be at least \(d/U\). The two arms must avoid the used rail sections internally and may end at a common point of the second rail. At such a tie the second turn is trivial. No repetition of a hub inside either used section is licensed.

Use base-two logarithms throughout. Put
\[
       \rho=\log(4L/n),\qquad \psi=\log(2U),\qquad
       q_0=\log(2+p/L).
\]
There is a constant depending only on the donor such that
\[
 \boxed{\displaystyle
          \log(2+L/(g+1))\le C_v U\psi\rho\,(q_0+\psi\rho).}     \tag{2}
\]
In the all-bare case one may omit dependence on the donor. The left side is controlled by the opportunity to use **whole** logical slots in a fresh comparison, not by a bound on an arm's chosen price alone.

For example, let g be fixed, \(p,L=O(D)\), \(D\to\infty\). Using \(\lambda=\log D\):

* If \(U\le C\lambda^{.1}\), then \(n\le D\exp(-\lambda^{.1})\) eventually.
* If U is bounded and \(n\ge D\exp(-\lambda^{.98})\), then \(n\le L\exp(-\lambda^{.005})\) eventually.

Indeed under a violation of the first claim \(L\ge n\) gives \(\log L\sim\lambda\), and \(\rho,q_0=O(\lambda^{.1})\), \(\psi=O(\log(2\lambda))\). The right hand side of (2) is \(O(\lambda^{.3}\log^2(2\lambda))=o(\lambda)\). Under a violation of the second claim we still have \(\log L\sim\lambda\), while \(q_0=O(\lambda^{.98})\), \(\rho=O(\lambda^{.005})\). Now (2) has right side \(O(\lambda^{.985})=o(\lambda)\). Both consequences still hold for \(g\le D^{1-\epsilon}\) at any fixed \(\epsilon>0\).

## 2. Few tiny minima

Use a power of two P between \(64(v+1)U\) and \(128(v+1)U\), taking \(v=1\) in the all-bare case. Thus \(\log P=O_v(\psi)\). For any \(H\ge1\) count sites with \(\min A_i\le H\). Split by the sum modulo two of their chosen minimum and \(\pi_i\). In either class there are no two coordinates at difference within \(R/(8U)\) of a power \(R\ge16U(H+1)\). The target b obtained by subtracting both chosen prices from R has the required parity, and its difference from d is at most \(R/(8U)+2H\le R/(4U)<d/U\). This contradicts (1).

As in [Vivian 541 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5b1b33a6/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-541.md), enclose the axis in an integer half-open dyadic cell of length W with \(L\le W<2L\). Whenever a cell has length \(2R\) with \(R\ge 2P(H+1)\), subdivide into P equal children. At most half the children can meet a given phase class since opposite children are separated by translation R and their length is at most \(R/(8U)\). All surviving cells have integer lengths. With \(H=L\,P^{-10\rho}\), if \(H\ge1\), at least \(10\rho-4\) subdivisions can be made: the test applies down to a parent of length \(4P(H+1)\le8PH\). Integer counting then bounds the two classes together by \(2W\cdot2^{4-10\rho}<n/2\).

If \(H<10(g+1)\), inequality (2) already follows from \(L/(g+1)<10P^{10\rho}\). Otherwise retain at least \(n/2\) positions with minimum above H. Their arms must be nonbare. The all-bare case is therefore finished.

## 3. Colors at increasing scales

Set \(s_0=\max(3,g)\), \(s_j=P^j s_0\), using integer g. For each retained position i and \(j\ge1\) with \(s_j\le L\), choose one actual offer
\[
                Q-r\in A_i,\qquad s_j\le r\le v s_j ,
\]
with Q dyadic. To recall the construction, write its arm as k raw terms and u units, \(u-k\le g\). Join these terms and \(s_j\) fresh ordinary donors in a ring with \(\min(u,k)+s_j\) ordinary joins, the others identifications. The forced dyadic traverses them all; the charged donor total minus \((u-k)_+\) is between \(s_j\) and \(v s_j\).

Use colors \((Q,\pi_i+Q-r\bmod2)\). The powers lie in \([H,p+vL]\); the number of colors needed is
\[
                              q=O_v(q_0+\psi\rho).
\]
For each of these colors c let \(X_c(s)\) consist of retained positions admitting **any** offer of that color with discount \(0\le r'\le s/(16U)\). These sets increase with s. A chosen color outside its set at \(s_j\) is new at that position. It cannot be new there again, since \(v s_j\le s_{j+1}/(16U)\).

Put \(W_0=4(v+1)\). Use the aligned partition of the integer axis into cells of length \(W_0s_j\) with P equal children of length \(W_0s_{j-1}\). At a chosen color c of i, the target \(z_i+r\) or \(z_i-r\) is inside its cell by taking the direction of more room. The child containing the target cannot meet \(X_c(s_j)\). Otherwise the displacement differs from r by at most \(s_j/(16U)\). The required b for a hit at \(2Q\) is \(r+r'\), which has the required parity by the common color and is within \(s_j/(8U)<d/U\) of that displacement. The two sites are different since \(r\ge s_j\). This is the contradiction to (1). Thus every cell in which c is chosen has an empty child for this color.

## 4. The sparse potential

For each color at level j use the sum, over cells of length a there, of
\[
                         m\log(ea/m),
\]
where m is the count of \(X_c(s_j)\) in that cell, with zero contribution for \(m=0\), and e denotes the base of natural logarithms. The expression is nondecreasing for \(m\le a\). The occupied cells together have length at most \((1+2W_0)L\) and at most n sites. Concavity, or Jensen's inequality with weights a, gives the sharper cap
\[
                     n\log(e(1+2W_0)L/n)=O_v(n\rho)
\]
for each color, **without paying L**.

Moving to a coarser level first adds positions in the previous cells without decreasing the potential. Merging P cells of counts \(m_i\) into one of count m adds
\[
            m\left(\log P+\sum_{i:m_i>0}(m_i/m)\log(m_i/m)\right)
\]
when \(m>0\). This is nonnegative, and at least \(m\log(P/(P-1))\ge m/P\) whenever one cell is empty. In a cell with c chosen and not new, the number of such choices is at most m. The potential therefore pays at most \(O_v(P q n \rho)\) nonnew choices in all. New choices number at most qn. Comparing with \((n/2)\lfloor\log_P(L/s_0)\rfloor\) and using \(P=O_v(U)\) proves (2).

The argument tests each pair separately. No summation of open paths on unrelated labels enters, and no quantitative upper limit on the physical order of a slot has been assumed.
