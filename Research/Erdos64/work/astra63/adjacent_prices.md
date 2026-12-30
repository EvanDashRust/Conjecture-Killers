# Almost linearly many different adjacent prices

30 December 2026 UTC. For a finite actual price set A put
\[
                 j(A)=|\{t:t,t+1\in A\}|,\qquad p(A)=\max A.
\]
For every [ordinary body](linear_raw_parity.md#1-theorem) strictly below the one-defect minimum N, and every nonbare ordinary chain strictly below N including its leads, we have
\[
                         j(A)\ge c\,p(A)/\log(2p(A)).            \tag{1}
\]
Here c is an absolute unevaluated positive constant. We count **different locations** of unit changes. They need not be independently usable, and their union need not be a single long interval.

The proof uses the movement argument in [linear parity](linear_raw_parity.md), but spends adjacent pairs directly. A reflection inside a common downstream price band avoids a logarithmic cost in the distance to the next power. This is related to [three reflections at half density](local_minimum_prices.md#reflections-between-extremes), with the extra input that all cap menus after translation are subsets of one and the same terminal menu.

## 1. A half-density estimate paid by adjacent prices

First take an ordinary body with maximum p, through menu A and \(j=j(A)\ge1\). Follow [the maximizing descent](linear_raw_parity.md) until a body has a maximizing route using only bare edges. Fix a unit pair in that last body. Every distinct sum of advances translates that pair to a different adjacent position in A. Thus the sum of the excess cardinalities of the advances is at most \(j-1\). By [ordinary movements](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus), the total drop over all nonplain steps is \(O(j)\).

The last body has maximum \(O(j)\) as well. Use [the all-bare argument](linear_raw_parity.md#2-a-terminal-route-using-no-child) with these two changes. Each movement total at a chosen nonbare slot gives a **different** adjacent pair by fixing its unit step. Hence t in that argument is \(O(j)\). An interval from [linear omission](linear_omission.md#1-statement) contributes its whole width to j. Translation through the previous fixed advances preserves the count. This proves the stated last-body estimate including when the entire opening is bare, by the same absolute order test there.

Let n count the plain steps. We now know
\[
                    2n\le p\le2n+C_0j .
\]
Use \(x_i\) for the sum of maximum advances strictly before plain step i and \(B_i\) for its whole opposite cap menu. As in [linear parity §4](linear_raw_parity.md),
\[
       x_i+B_i\subseteq A,\qquad
       (B_i+B_l+x_l-x_i)\cap\{2^q:q\ge 2\}
                                 =\varnothing\quad(i<l).         \tag{2}
\]
Choose a power \(Q_i\in B_i\), including one when the opposing cap is just an edge. All \(x_i+Q_i\) are distinct. Equality at \(i<l\) gives a simple cycle of length \(2Q_i\), with \(Q_i>Q_l\ge1\). Consequently
\[
                             |A|\ge p/2-C_1j .                   \tag{3}
\]
This argument does not require a bound on the cap prices or a parity convention on the interruptions.

For a serial chain of at least two raw blocks we actually have \(j(A)=\Omega(p)\). Fix a unit pair on a block of smallest maximum and vary the remaining blocks at all their independent prices. The remaining sum has excess cardinality at least a constant times the sum of the remaining maxima by [linear ordinary counting](linear_terminal_unbounded.md#1-statement) and the unit pairs. That sum pays at least half of all block maxima. The total units are at most the block count plus one. For a single block (3) survives either or both leads by increasing the constant. Thus (3) holds for every nonunit \(B_i\), with \(j(B_i)\) its own count.

## 2. The same adjacent positions can pay only a bounded number of times at one scale

Fix dyadic \(D\ge64\) and consider the nonunit caps with \(D\le b_i=\max B_i<2D\). In an origin window \([u,u+D/32)\) let
\[
   Z=\#\{t:t,t+1\in A,\quad u\le t\le u+3D\}.
\]
If there is a cap in the window then \(Z\ge1\), and \(j(B_i)\le Z\). On any integer interval I in this enlarged window,
\[
                         |A\cap I|\le |I|/2+Z+1 .              \tag{4}
\]
Pair consecutive sites disjointly. At most Z pairs are doubly occupied.

For each cap put \(H_i=[x_i+1,x_i+b_i]\cap\mathbb Z\) and \(T_i=x_i+B_i\). By (3) and (4),
\[
      |(A\cap H_i)-T_i|\le C_2Z,\qquad
      |A\cap I|\ge |I|/2-C_3Z\quad (I\subset H_i).             \tag{5}
\]
The second bound is for integer intervals and follows by using (4) on both complementary portions. The constants are independent of D and Z.

Discard just the last origin in the window, reserving its index l. At every earlier i put \(c_i=x_i+D/2\) and
\[
                     J_i=[c_i-D/8,c_i+D/8]\cap\mathbb Z .
\]
This entire symmetric interval is in both \(H_i,H_l\). If \(a,b\in J_i\) are reflected across \(c_i\), one cannot have \(a\in T_i,b\in T_l\): their underlying cap prices sum with the forward shift in (2) to
\[
                          a+b-2x_i=D .
\]
Therefore only \(O(Z)\) two-point reflection pairs are doubly occupied by A, using (5) on the two missing subsets. By the lower count on \(J_i\) in (5), only \(O(Z)\) pairs are empty as well. The fixed center costs at most one. In the two-coloring by membership in A, at each earlier center at most \(O(Z)\) positive distances in this interval give equal colors.

For three distinct earlier centers \(r,s,t\), take
\[
                         r+s-t,\quad s+t-r,\quad t+r-s .
\]
Their pairwise midpoints are the three centers. Each testing distance is a difference of centers and is below \(D/32\). At least one reflection has equal colors. If h centers remain, a choice of a center and one of its \(O(Z)\) exceptional distances leaves at most \(2h\) choices of the other ordered pair. Thus \(h(h-1)(h-2)=O(Zh^2)\), giving \(h=O(Z)\). Restoring the reserved station costs one. This bound has no loss in D, even when the window contains only one price class of very short spatial extent.

## 3. Aggregation

Take disjoint windows of width \(D/32\) covering the x axis. Their enlargements have multiplicity at most 97. Thus only \(O(j)\) nonunit steps have cap maximum in the given dyadic class. For maximum below 64, each nonunit cap contributes an actual adjacent position at distance at most 64 ahead of its different origin, so \(O(j)\) such steps occur. There are \(O(\log(2p))\) classes since each cap is individually usable on a root path after its fixed prefix.

No two consecutive steps of the descent can both have direct opposing edges, since then (2) gives a square. The number of direct steps is therefore at most the number of other steps plus one. Nonplain steps cost \(O(j)\), by §1, giving \(n=O(j\log(2p))\). Apply (3)'s preceding maximum estimate. The chain conclusion of (1) follows as in §1.

An equivalent weighted use is that a given price interval witnessing many nested branches can be charged by the root's adjacent positions **localized in that interval**, provided each selected translated cap hull fits in it and the window argument is run on their origins. This does not automatically remove the number of scales: the same root adjacent pair might have a realization in more than one cap at different scales.

## 4. A consequence for an even-only run

For any chain A write \(H\) for its largest run of consecutive integers in the menu, counting sites. Pair the prices at gaps one by selecting alternate edges in every run. This yields at least \(j(A)/2\) disjoint adjacent pairs. A prescribed parity therefore has at least \(j(A)/2\) prices which **can be changed to the opposite parity by one** with unchanged ends. This is an additional location assertion to [the linear parity count](linear_raw_parity.md), not a claim that H tends to infinity. For example any family of additions where one term offers all even increments from zero to an even number h and another offers these adjacent pairs gives the full union of translated intervals of width \(h+1\) starting at the lower members. Independence on the tested path is required here.

[Finite controls](check_adjacent_prices.py) and [receipt](check_adjacent_prices.txt) check the reflection and support-count bookkeeping. No numerical value of the absolute density constant or proof-assistant verification is claimed.
