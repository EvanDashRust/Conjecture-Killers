# Aligned plain steps separated by adjustable movements

29 December 2026 UTC. Written arithmetic argument, using [aligned service](mixed_aligned.md) on individual runs and [local reflections](local_minimum_prices.md) for one application. The new count allows a change in the parity of the two-track price through arbitrarily many separate nonplain steps. Only simultaneous choices on the tested segment between two plain steps are required.

## 1. Data and conclusion

On a chain write n for the number of plain steps. Let the other steps between them be interruptions. At a plain site take the reference advance two. At an interruption j there are two available advances
\[
                   u_j,\ u_j+\delta_j,\qquad
             u_j\ge1,\qquad \delta_j\in\{1,2\}.
\]
Put \(B=\sum_j(u_j+\delta_j)\), ignoring any interruptions before the first plain site or after the last.

At every plain site, except b unserved positions, take either

* a unit price, or
* an even power \(P_i\ge4\) and an odd price \(Q_i+1\), where \(Q_i\ge2\) is a power of two.

Both prices in the second case can be chosen independently in their respective tests. Assume that all the chosen prices are at most \(H\ge8\). The arithmetic hypothesis is that, between any two served plain sites in order, the sum of one price at each and **all advances from the first site up to but excluding the second** avoids powers of two at least four. This holds separately for every choice of advances in this intervening segment.

With \(L=\lceil\log_2(2H)\rceil\) and an absolute constant,
\[
                         n\le C L^2(H+B+b).                   \tag{1}
\]
In particular there is no factor counting all the runs between interruptions in the price term.

## 2. Choosing the coordinates

Fix \(q=100L\). Group the interruptions with \(\delta_j=1\), in their given order, into full successive blocks of q, leaving a possible shorter final block. In each full block select two consecutive members with as few plain sites between them as possible. Set aside the plain sites strictly between those two. At most \(n/(q-1)\) sites are set aside in total by averaging over the disjoint internal gaps. A retained site is served and not set aside.

Use the larger advance at all interruptions of difference two, and at the two selected interruptions in each full block. At the others use the **even** advance. The coordinate \(x_i\) of a plain site is the sum of the reference advances before it. For two retained sites either all or none of the two selected members of each pair occur between them. Whenever a difference-two interruption or a whole selected pair intervenes, the physical pair test can use \(x_j-x_i-2\) as well as \(x_j-x_i\). In particular this holds at **every odd coordinate difference**, since having neither would leave only even advances. Reducing the cost on a pair of selected interruptions uses two genuine unit changes in that segment.

Cut the chain at each difference-two interruption and at the first member of every selected pair. This gives blocks I of plain sites with at most \(2q\) interruptions between their first and last plain sites. Indeed their difference-one interruptions span at most two consecutive groups, including the possible shorter final one. Ignore empty blocks. Two retained sites in distinct blocks can make the change by two. Write \(N_I\) for the number of all plain sites in I, \(b_I\) its original unserved count and \(B_I\) its sum of maximum interruption advances internally. By [the no-B case of aligned service](mixed_aligned.md#counting-lemma) on each of the at most \(2q+1\) pure runs in I,
\[
                       N_I\le14 b_I+C_0 qH                     \tag{2}
\]
with an absolute \(C_0\). Indeed any pure run has costs spaced exactly two, and one can take the first power strictly above H for that test. We have used the original served sites, even if set aside later.

Take S a power of two with
\[
                 100(C_0+1)qH\le S<200(C_0+1)qH.
\]
Blocks in which \(2N_I+B_I\ge S-H\) contain only \(O(b+B)\) plain sites altogether. In each such block (2) implies \(28 b_I+B_I\ge S-H-2C_0qH\ge S/2\), so (2) also bounds \(N_I\) by \(O(b_I+B_I)\).

## 3. The image count

Let u and e count retained unit and retained even-power positions respectively. Use the two images
\[
 \begin{array}{ll}
                    x_i-1,\quad x_i+1 &\text{at unit sites},\\
                    x_i+P_i,\quad x_i-P_i+S &\text{at the others}.
 \end{array}                                                    \tag{3}
\]
All \(2u+2e\) images are distinct.

* A collision between unit images requires displacement two and gives a square.
* Equal signs between power images at different sites give twice the larger power. A mixed collision gives S since \(S>P_i+P_j\). At one site the two images are distinct.
* At a collision of a power image of i with a unit image of j, j is farther along the chain. With the first power image the cost is \(2P_i\) or \(2P_i+2\), and with the second it is S or \(S+2\). In both cases the coordinate difference is odd. The available reduction by two rules out both overshoots.

At every retained even-power position i **outside** the large blocks of Section 2 put a further image
\[
                            w_i=x_i-Q_i-1+S .
\]
No such image coincides with an image in (3).

* A coincidence with \(x_j+P_j\) gives \(x_j-x_i=S-Q_i-1-P_j>0\) and price S. With \(x_j-P_j+S\) it gives \(x_j-x_i=P_j-Q_i-1\), an odd difference. If positive use the reference price \(2P_j\), and if negative use the reduction of \(2Q_i+2\) to \(2Q_i\). This is at least four even when \(Q_i=2\).
* If \(w_i=x_j+1\) at a unit site the price is S. If \(w_i=x_j-1\) there, then \(x_j-x_i=S-Q_i\ge S-H\) and the price is \(S+2\). The two sites are in distinct blocks, since i is outside a large block. The reduction by two is again available.

The further images have multiplicity at most L since fixing \(Q_i\) and \(w_i\) fixes the coordinate. There are at most \(n/2+O(B+1)\) retained units, since consecutive pure-run units give a square. Thus there are at least \(n/2-n/(q-1)-O(B+b+1)\) further images counted with multiplicity. All the images lie in an interval of at most \(2n+B+S+3\) integer sites. Consequently
\[
 2n-2b-\frac{2n}{q-1}
       +\frac{n/2-n/(q-1)-O(B+b+1)}{L}
                           \le 2n+B+S+3.
\]
Using \(q=100L\) and \(S=O(qH)\) proves (1).

## 4. Application to actual nested steps

For a plain maximizing step the opposing branch is a unit or two leads around a full connected two-terminal graph. The fresh bivalent comparison yields an even power through these leads. The interior terminals are distinct bivalents with all other sites full. If adjacent, their edge gives price three after restoring the leads. Otherwise add a terminal edge in a comparison of that interior, forcing a dyadic and thus price \(Q+1\) after restoring the leads. This is [the usual plain-step calculation](general_pole_geometry.md#a-maximizing-descent). Both prices are at most the opposing maximum. For the pair test use [nested substitution](no_raw_prices.md#the-clock-for-selected-positions) with one actual opposing cap at each endpoint and all intermediate advances chosen independently. Neither simultaneous use of two cap prices at one site nor an extra charge at a zero join is needed.

With \(K,M,R\) from [local pricing](local_minimum_prices.md#3-the-maximum-circuit-price), this gives
\[
                             R\le C K^2 M\log^C(2K).            \tag{4}
\]
Indeed \(R\) is already polynomial in K by that result. Use \(F=\lceil C_1 KM\log^{C_1}(2K)\rceil\) from its density test and \(H=\lceil F\log^9(2R)\rceil\), increasing H to at least eight. We show \(R=O(KH\log^2(2R))\).

Otherwise take a contrary sequence and the same chain of \(\Omega(R/K)\) plain and thin moves from that proof. The thin count for a chain of length m is \(O(m2^{-c\sqrt{\log m}})\), by the [clock estimate](no_raw_prices.md#the-clock-for-selected-positions) with fixed advance and connector bounds there. Here \(m\to\infty\) and \(\log m\) is comparable to \(\log R\), since \(R/K\gg H\ge K\). Consequently for the n plain steps we have \(B=o(n/\log^2(2R))\). Use any fixed pair of moves supplied at each thin step, of difference one or two. With any reference choice the plain positions lie in a span of \(O(n)\), so [the local count](local_minimum_prices.md#1-a-finite-test-for-arbitrary-sets) bounds the number of opposing maxima above H by
\[
 O\left(\log^2(2R)+n\log(2F)/F+
              F(n/H+\log(2R))\log^3(2R)\right)
                         =o(n/\log^2(2R)).
\]
Here \(K\to\infty\) by the earlier polynomial result. Take these positions unserved. Since \(H=o(n/\log^2(2R))\), (1) is impossible. This proves (4).

[Arithmetic controls](check_interrupted_alignment.py) and [receipt](check_interrupted_alignment.txt) check the placement identities, the reference choices and the counting estimates. They do not verify the graph hypotheses.
