# Only logarithmically many end positions need price protection

This is a finite version of [two-sided station rigidity](double_station.md). No relative gap, charged margin or fixed-omission hypothesis enters. The endpoint loss below is polynomial in the logarithm of the largest cost. The [one-sided ramp](double_station.md#limitation-and-controls) shows why an endpoint loss is needed.

## Statement

Consider a **finite line** of stations with positive integer arm costs \(a_i\) and positive integer step costs \(b_i\) between successive stations. Fix an integer \(t\ge1\). Give each step an auxiliary integer length \(1\le s_i\le\min(t,b_i)\). For \(i<j\) let \(B_{ij},x_{ij}\) be the sums on the intervening steps of b and s respectively. Assume for every \(i<j\) a power of two \(P_{ij}\ge2\) satisfies
\[
         1\le a_i+B_{ij}+a_j-P_{ij}<t+x_{ij}/2.                \tag{1}
\]
Set
\[
        P_* =2\max_i a_i+\sum_i b_i,\quad
        L=1+\lceil\log_2 P_*\rceil,\quad K=40(t+L)L^2 .
\]
At every station whose s-distance to **both ends** is at least \(2^{80}tK\) one has
\[
                      a_i\le 2^{600}t,\qquad
                      b_{i-1},b_i\le 2^{666}t.                  \tag{2}
\]
The constants are deliberately loose. For fixed t only \(O_t(\log^3(2P_*))\) stations can lie in the two unprotected end segments since \(s_i\ge1\). For the actual station chains of [the logical transfer](arm_chain_bound.md#logical-distance-between-marks) one may take t equal to the bounded logical gap plus one, and \(s_i\) the logical step lengths. The pair hypotheses require the two arms and intervening steps to give their independent intervals on each test. One common exterior label is sufficient. With different labels one must still verify the exclusions on the tested chain.

## An arm of controlled cost in every K-step block

Renumber such a block \(0,\ldots,K\). Suppose every arm there exceeds \(10tK\). Partition the interior stations by \((P_{0i},P_{iK})\), giving at most \(L^2\) classes. In a single class the powers for all ordered increasing pairs i,j within the class are the same. Indeed
\[
 a_i+B_{ij}+a_j
 =P_{0j}+P_{iK}-a_0-a_K-B_{0K}+e_{0j}+e_{iK},
\]
with e the errors from (1). The pair lows thus vary by at most \(2t+tK\). After subtracting their errors the spread is below \(4tK\), smaller than the least power in question because each arm exceeds \(10tK\).

Write \(a,g,b\) for the three consecutive b-gaps of any four of the class in order. Comparing pairs \(12,34,13,24\) as in the [four-position test](signed_arm_access.md#four-positions-in-a-window) gives
\[
                             g<2t+(a+b)/2.                      \tag{3}
\]
Take a closest pair at b-distance u in the class. On either exterior side, the region of distance less than \(8t+2u\) from that pair has at most \(8t+3\) further points, by integer spacing at least u. Each further dyadic annulus \([R,2R)\) starting at \(R=8t+2u\) and doubling contains at most one point on that side. Otherwise use the closest pair and two points of that annulus. The middle gap is at least R and the outer gaps at most u and R, violating (3). There are at most L annuli on each side. A class of size at most one needs no such argument. Thus every class has at most \(16t+8+2L\) sites. Their sum is below \(K-1\), impossible. This proves the assertion.

## A local power bound

Choose an origin 0 with arm c and a station i to its right at s-distance x. The same assertions hold after reflection. If both tails from the origin have s-length at least \(512H\), where \(H=\max(c+x+t,tK)\), then
\[
                              P_{0i}\le2^{14}H.                  \tag{4}
\]
Suppose instead \(P=P_{0i}>2^{14}H\). Take the first station j on the left with \(y=x_{j0}>x+2c+2t\), so \(y\le3H\). Exactly as in [linear growth](double_station.md#linear-growth-from-any-origin), the low of the crossing pair ji exceeds P by more than \(t+(y+x)/2\). Its value is \(P+P_{j0}-2c+e_{0i}+e_{j0}\), forcing \(P_{j0}=P\). A smaller choice would leave the low below \(2P\), and at a larger choice the low would exceed the larger power by more than the allowed error but lie below its double.

In reverse compare j to each station on the right with s-coordinate z in \([10H,512H]\). Each anchored power is P since \(z>y+2c+2t\) and the two errors sum to less than \(P/4\). Take the first station at coordinate at least \(10H\) and its next K steps. All lie at coordinates at most \(12H\). One of them has arm cost at most \(10tK\le10H\). At a later station with coordinate between \(100H\) and \(102H\), the anchored low therefore increased by at least \(78H\), more than the allowed error \(t+51H\). This proves (4).

## Removing the logarithm from the interior cap

We record a numerical form of the [small-arm test](cyclic_station.md#small-arms-in-a-well-populated-interval). Suppose a consecutive piece has s-length at least r and b-length at most \(Jr\), with \(J\ge1,\ r\ge2^{22}J^2t\). Some arm there costs at most \(r/100\).

Indeed take \(m=\lceil1000J\rceil\) pieces of s-length at least \(r/(2m)\) by cutting at successive cumulative fractions of the s-total, rounding to stations. Some piece has b-length at most \(Jr/m\le r/1000\). Take one step in each of its two outer quarters with b-cost at most \(16Jt\), possible by the s-length lower bound and averaging. The intervening b-gap is at least \(r/(4m)-2t>20Jt\). The four-position difference is strictly positive by \(g>2t+(a+b)/2\). Its size is at most \(2g+2t+(a+b)/2<r/100\). If all four arms exceed \(r/100\) every relevant power exceeds that difference, impossible by divisibility. This proves the test.

If both tails from the origin have s-length at least \(P=P_{0i}\), then
\[
                          P\le2^{64}(c+x+t).                    \tag{5}
\]
Otherwise the crossing proof of (4) applies with the left y at most \(3(c+x+t)\) and right coordinates in \([P/100,P/8]\). All these anchored powers are P. The stations between \(P/100\) and \(P/50\) have s-span at least \(r=P/200\) and b-length at most \(2P\). The small-arm test with \(J=400\) gives an arm of cost at most \(P/20000\). At the first coordinate at least \(P/10\) the anchored low has increased by at least \(P/10-P/50-P/20000\), exceeding the permitted error \(t+P/16\). This proves (5).

## Applying the two bounds in order

Let station 0 satisfy the endpoint distance in (2), and let its arm be c. Within K steps to its right there is an arm of cost at most \(10tK\). Use that station as temporary origin for (4), with target 0, or take this bound directly if it is station 0. Thus \(c\le2^{19}tK\). For any station at s-distance \(x\le c+t\) on either side, (4) from 0 applies with \(H\le2^{21}tK\). Its power is at most \(2^{35}tK\). Hence (5) is available for every one of these pairs.

Suppose \(c>2^{600}t\). For \(x\le c\) the corresponding powers are in \((c/2,2^{66}c]\) by (1) and (5). Take the 70 right-hand windows
\[
                      [4^{-j}c,\tfrac32 4^{-j}c],
                             \qquad 1\le j\le70 .
\]
For each, the stations within the window have s-span at least \(r=4^{-j}c/4\), and their total b-cost is at most \(2^{67}c\) by the bound at their last station. Use \(J=2^{69+2j}\). The small-arm test applies since \(c/t>2^{600}>2^{162+6j}\). Choose an arm at most \(4^{-j}c/400\). For two chosen stations with coordinates \(x<y\), we have \(x\le3y/8\), so the two anchored lows differ by at least \(y-x-x/400>t+y/2\) in increasing order. All 70 powers are distinct, impossible. This proves the bound for c. Applying (5) at the two neighbors yields \(b_{-1},b_0\le2^{666}t\), as claimed.

## Finite checks

Run `python -B check_finite_station.py`. The [control](check_finite_station.py) with its [receipt](check_finite_station.txt) checks the common-power annuli, the geometric window constants, and the signs and shell equations for [cyclic stations](cyclic_station.md). These are arithmetic checks, without formal verification of the proof.
