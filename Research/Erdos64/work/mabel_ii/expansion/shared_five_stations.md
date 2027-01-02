# A finite half-density contradiction from five real stations

2 January 2027 UTC. A graph with many two-arm tests can force **one exact target** despite a vanishing deficit from half in every tested menu. This uses two adjustable paths in the eventual physical cycle. The auxiliary odd cycle below has five vertices and exists only to select one of the pairs.

## 1. The finite test

Let \(S\) be a set of h different integer positions of span at most L. At each i take a set \(A_i\) of available integer prices. For a fixed even target \(2R\) suppose
\[
               2R-|j-i|\notin A_i+A_j\qquad (i\ne j).        \tag{1}
\]
Write \(t=|j-i|\). On each pair choose **any** integer interval \(J_{ij}\) symmetric under \(x\mapsto 2R-t-x\), containing \([R-L,R+L-t]\). One can use the displayed interval itself. Define
\[
          D_{ij}=|J_{ij}|-|A_i\cap J_{ij}|-|A_j\cap J_{ij}|.
\]
It counts prices in the interval for which **both** the first option and the reflected second option are absent, since the two options cannot both be present. Then for \(h\ge5\)
\[
                       \boxed{\quad
          \max_{i<j}D_{ij}\ge\frac15\left\lfloor\frac{h-3}{2}
                                                       \right\rfloor .\quad}       \tag{2}
\]
In particular if both menus on every such interval contain at least half its cardinality minus E prices, then \(h\le20 E+4\). This does not require simultaneous realizations involving three stations. Nor does it require residue information, density one, or a single menu common to the stations.

For any ordered \(a<b<c<d<e\) consider the five offsets
\[
 \begin{array}{c|rrrrr}
 i&a&b&c&d&e\\ \hline
 x_i&a-b+c-d&d-c&b-d&c-b&b-c+d-e.
 \end{array}
\]
Every \(|x_i|\le e-a\). On the auxiliary cycle with edges \(ab,bc,cd,de,ea\),
\[
                         x_i+x_j=-|i-j| .
\]
Consequently the bits \({\bf1}_{R+x_i\in A_i}\) never have adjacent ones. Some two adjacent bits are zero by oddness. Their pair pays one of the omissions measured by \(D_{ij}\), since both prices are between \(R-L\) and \(R+L\), hence both are in \(J_{ij}\).

Fix a,c,e so there are at least \(r=\lfloor(h-3)/2\rfloor\) remaining positions on each of the two intervening open intervals. Choose r positions B on the left and r positions F on the right. Vary \(b\in B,\ d\in F\) independently. For an edge ab or bc at fixed b, its queried price at b depends on d with coefficient one. For cd or de at fixed d the price at d depends on b with coefficient minus one. For ae each offset occurs at most r times, by fixing b and solving for d. Thus
\[
              r^2\le \sum_{b\in B}(D_{ab}+D_{bc})
                  +\sum_{d\in F}(D_{cd}+D_{de})+rD_{ae}.       \tag{3}
\]
This proves (2). The site bound follows from \(D_{ij}\le2E\) and \(2\lfloor(h-3)/2\rfloor\ge h-4\).

The result is hereditary. For example put
\[
              E_i=\max_{j\ne i}
                (|J_{ij}|/2-|A_i\cap J_{ij}|)_+ .
\]
On sorting these numbers in increasing order, \(E_{(k)}\ge(k-4)/20\) for every \(k\ge5\). In particular their sum is at least \((h-4)(h-3)/40\). The proof restricts to the k best sites and keeps the original intervals.

## 2. Only prefixes are needed

Take \(L\le R-1\). We may choose, on every pair,
\[
                           J_{ij}=[1,\,2R-1-t].
\]
More generally the lower endpoint can be any integer \(l\le R-L\), using \(2R-l-t\) as the upper endpoint. Thus an even target is forced if the h station menus have prefix deficits \(o(h)\) from half just through the indicated price caps. For example, for \(L\le R/2,\ h\asymp R\), no estimate is needed on prices above \(2R\) or on prefixes shorter than \(3R/2-1\). Uniformity of the prefix estimate matters since a cap depends on the other station.

In a physical application take a simple rail, with positions the actual number of edges from its first vertex. From each position suppose the offered paths lead to the same real vertex q outside the rail, missing the rail after their start. Suppose paths at distinct stations can be chosen independently with intersection only at q. If \(2R\ge4\) is dyadic and the graph is dyadic-free, then (1) holds. Otherwise two such choices and the intervening rail are **one simple cycle of length \(2R\)**. The same proof permits pairwise compatibility for every pair being used, with no five-way disjointness at all.

Apply this to the obstruction of [the common-power theorem](shared_same_power.md#1-statement), at \(2R=P\asymp m\). Split the selected list into boundedly many rail bins of span at most \(P/4\), taking a bin with \(h\gtrsim m\) starts. Every menu has maximum at least P. Except for at most half this bin each station therefore has a prefix, at a cap in \([3P/4-1,P-1]\), with deficit at least \(c m\) from half for some fixed \(c>0\). Indeed use the sorted bound in §1. Removing the station's \(o(m)\) fixed approach and measuring the residual price at the correspondingly shifted cap loses \(o(m)\) in this deficit. This conclusion uses neither the signed minimum bound nor a global price growth estimate.

As a consequence the common-power obstruction is impossible if a linear number of its **actual** menus contain translates by \(o(m)\) of ordinary raw or nonbare serial menus of maximum at least P, each with width plus largest logical circumference \(o(m)\), under the [prefix input](../../astra63/half_addition.md#3-all-prefixes-above-an-ordinary-bodys-logical-scale-and-width). Apply the proof to those stations alone. If the translation is nonnegative, a maximum of at least P **after** translation suffices. More generally if the station charges are \(u_i=o(m)\) and the translated maxima are \(P-o(m)\), the last \(o(m)\) prices lost at the cap change the count only by \(o(m)\). The prefix theorem has additional ordinary-body hypotheses. An arbitrary one-spare graph meeting the common-power theorem need not have those properties.

## 3. A second test using only suffixes below the midpoint

Here no station needs a single option above R. For each pair use
\[
             J_{ij}=[R-t,R],\qquad
             D_{ij}=t+1-|A_i\cap J_{ij}|-|A_j\cap J_{ij}|.
\]
Again assume (1). Suppose \(a,e\in S\) are fixed extremes, and an interval I between them has length v and distance at least v from either extreme. Suppose I contains \(3r\) positions \(b<c<d\) in three ordered classes of r each, with all choices allowed. Then
\[
                                   \max_{i<j}D_{ij}\ge r/5.    \tag{4}
\]
Use the auxiliary cycle \(a,b,d,e,c,a\) and offsets
\[
 \begin{array}{c|rrrrr}
 i&a&b&c&d&e\\ \hline
 x_i&a-b-c+d&c-d&b-d&b-c&c+d-b-e .
 \end{array}
\]
These are nonpositive by the two margins at I. Each adjacent pair sums to minus its distance, so both prices are now in its much shorter \(J_{ij}\). At least one edge has both options missing. At fixed ends of each edge, the queried offset determines one of the remaining free sites among \(b,c,d\). In order around the cycle use d, c, b, d, b respectively. Consequently a fixed edge and a fixed missing price pay for at most r choices on ab, de, ec, ca, or at most one choice on bd. Indeed the first four types have **one** free site after determination, and the bd type has none. The total paid is at most \(5r^2\max D_{ij}\). There are \(r^3\) triples, proving (4).

If \(S\subseteq[0,m]\) has size at least \(\rho m\) for fixed \(0<\rho\le1\) and m is large then \(r\gtrsim_\rho m\) is available. Take a and e at the extremes, put \(v=\lfloor\rho m/8\rfloor\) and omit sites within v of either. Split the remainder of \([a+v,e-v]\) into intervals of length at most v. Some interval has \(\gtrsim\rho^2m\) sites, enough to supply the classes. The use of this shorter suffix interval therefore still gives a **linear** deficit. In particular if \(R=P\) is a common power used at h such stations, each having
\[
                    |A_i\cap[P-t,P]|\ \ge\ t/2-o(m)
                          \quad (0\le t\le\min(m,P-1))
\]
uniformly, then (1) is false for the target \(2P\). Here first restrict to one dense bin shorter than P when \(P\asymp m\).

An example of the scope is a dense list of translated ordinary menus at authenticated stations, each with maximum \(P+o(m)\), P common dyadic and comparable to m. Under the [suffix bound](../../astra63/uniform_windows.md#1-results) with logical circumference plus width \(o(m)\), (4) excludes this list. In applying the suffix bound to translated menus require their price shifts to be \(o(m)\), or their unshifted ranges long enough to contain all the tested suffixes. With \(o(m)\) shifts, endpoint errors cost \(o(m)\). It is enough to have any one prescribed suffix estimate of this strength, independent of the quoted input.

## 4. Scope of the two tests

The length of the rail and all prescription costs are physical. The first test may take \(2R=P\) even when P is only the least power at each of the stations. The second can take \(2R=2P\) to examine the prices immediately below it. If P is comparable to m, a positive-density sublist all satisfying either required asymptotic half bound is impossible. The same holds with an arbitrary common even target in a non-dyadic avoidance problem.

The finite implications do not prove half density on arbitrary one-spare graphs. A general linear cardinality estimate on each menu need not even constrain the tested prefix. In particular we do not conclude an absolute bound on logical circumference or physical order. Pair-specific integer deficits of order smaller than the station count are enough, so this reduces the required precision without claiming three simultaneous adjustments on a two-arm circuit.

[Finite checks](shared_five_check.py) and [receipt](shared_five_check.txt) cover 6,188 ordered quintuples, 2,100 suffix quintuples, 83,047 multiplicity bounds, 25,070 exact reflected deficits and 280 physical lifts. They require Python and NetworkX.
