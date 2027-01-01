# Repeating the short reflections inside the long one

1 January 2027 UTC. A quantitative use of the moving-window errors on genuine menus. We combine an approximate translation on **one whole interval** with reflected copies of a much smaller interval. This improves the exceptional upper range in [remote trimming](remote_trimming.md). All logarithms below are binary.

## 1. Result

Let P be a power of two, \(1\le D\le P\). Put \(J=\log(2+P/D)\). Use different integer positions in an interval of diameter at most P. At x use a positive integer menu \(A_x\subset[1,b_x]\), \(P\le b_x\le2P\). All pairs with their position differences avoid powers of two from four on. Require the following two estimates for each menu.

* Every suffix of t sites through \(b_x\) has at least \(t/2-D\) prices.
* Every interval of t sites in \([1,b_x]\) has at least \(t/2-C D\log^2(2+t/D)\) prices.

Then the number of positions is
\[
                           O_C\big(D\log(2+J)+J\big).                    \tag{1}
\]
This replaces a factor J by its logarithm when \(J=O(D)\). We do not assert a logarithmic improvement from the suffix hypothesis alone. Both inputs hold for the actual proper menus at scale \(D=C_0K\) by [signed half](signed_half.md#1-statement) and [moving loss](moving_loss.md#1-bound).

## 2. Local translations

First consider a group of upper heights \(3P/2\le b_x\le2P-1-n\) on a word of diameter at most \(D\le n\le P/32\). We claim that its size k satisfies
\[
                        k=O_C\big(1+D\min\{1,J\sqrt{n/P}\}\big).           \tag{2}
\]
The first bound \(O(D)\) follows by [interior reflection](remote_trimming.md#2-two-elementary-rules) at \(2P\). Thus it suffices to handle \(n\ge D\) with \(J\sqrt{n/P}\) smaller than a sufficiently small absolute constant. Assume \(k\ge4\).

Take the extreme positions as guards. Translate a chosen interior position to 0. Write \(x_-\) for the left guard, and
\[
                f(t)={\bf1}_{A_{x_-}}(t+x_-),\quad t\in\mathbb Z.
\]
For each interior x, on the central part of the reflected domain one has
\[
                       f(t)+f(2P-2x-t)=1
                        \quad\text{with }O(D)\text{ exceptions}.           \tag{3}
\]
In detail use the pair indicators \({\bf1}_{A_i}(t+x_i)\) and \({\bf1}_{A_j}(Q-t-x_j)\) for \(x_i<x_j\), at \(Q=2P\). They are disjoint. Their common interval consists of suffixes in the two menu coordinates by the upper bound on \(b_x\). It contains \([9P/16,23P/16]\) for P large and \(n/P\) sufficiently small. Hence the indicators are complementary there with at most \(2D\) exceptions. Use the comparisons between the guards, the left guard and x, and x and the right guard, at t and \(Q-2x-t\). The two arguments at x test the same price. This proves (3) whenever both arguments lie in the indicated common interval, since reflection is injective. In particular composing with the reflection at 0 gives, for every shift \(s=2x\) from an interior site,
\[
               \#\{3P/4\le t\le7P/8:f(t+s)\ne f(t)\}=O(D).               \tag{4}
\]

For every dyadic \(Q\le P\) with \(Q\ge32(n+1)\) use the same comparisons at 0, now on
\[
                        2n+2\le t\le Q-2n-2 .
\]
The domains are internal to every tested menu. The second count assumption gives
\[
              f(t)+f(Q-t)=1
              \quad\text{except on }O_C(D\log^2(2+Q/D))\text{ arguments}.  \tag{5}
\]
These comparisons need the full menus, without changing the chosen guards or their prices across the tests.

## 3. Many small cells

Choose a power T between \(128J\sqrt{Pn}\) and \(256J\sqrt{Pn}\), so \(T\le P/16\) in the remaining case. Divide \([0,P]\) into T-cells. In each \([a,a+T]\) use the integers from \(a+2n+2\) to \(a+T-2n-2\). Let \(E_Q\) count failures of
\[
                              f(t)+f(2a+T-t)=1
\]
over these parts of all T-cells in \([0,Q]\), for dyadic \(T\le Q\le P\). Now \(E_T=O_C(D\log^2(2+T/D))\) by (5). Moreover
\[
              E_{2Q}\le2E_Q+O_C(D\log^2(2+2Q/D)).
\]
Indeed reflect a right-half cell into the left half by \(t\mapsto2Q-t\). Both arguments change sign in the binary word except at the cost in (5). A failure then requires a failure in the left half. Thus
\[
                     E_P=O_C((P/T)D\log^2(2+T/D)).
\]
This last step sums the square logarithms with geometric weights. The discarded margins are only used to delimit the tests. They are never charged as errors.

By averaging over the T-cells of \([3P/4,7P/8]\), some cell has at most \(O_C(DJ^2)\) failed reflections and a total over all shifts in (4) of \(O(kDT/P)\) failed translations there. One can simultaneously attain twice the two averages by minimizing the sum of the ratios, ignoring identically zero costs. Keep at least half of the \(k-2\) shifts with individual translation costs at most \(A=C_1 DT/P\), for a sufficiently large constant \(C_1\), keeping 0. Write S for this retained set and m for its cardinality. If \(m\le 10A+1\) we have (2).

## 4. Rounding the translations to exact periods

On the cell just chosen set \(g(t)=\sum_{s\in S} f(t+s)\). For t at distance at least \(4n+4\) from the cell ends, every \(s\in S\) satisfies
\[
                            |g(t+s)-g(t)|\le A.
\]
Indeed we compare f at the distinct arguments \(t+s'\) for \(s'\in S\) and their translates by s. Also
\[
              \sum_{s,s'\in S}|f(t+s+s')-f(t+s)|\le mA .
\]
For each s the inner sum over \(s'\) is at least \(\min(g(t+s),m-g(t+s))\). Thus \(\min(g(t),m-g(t))\le2A\). Round \(g(t)/m\) to its nearest bit h. The margin \(m>10A+1\) makes that bit invariant under every s whenever both positions are in the indicated inner interval. Also h differs from f on at most \(2A\) sites there, since each such site costs at least \(m/2\) disagreements under the m translations.

Assume \(m\ge2\). On this interval h has period \(d=\gcd(S)\), where \(d\le4n/(m-1)\). Indeed every nonzero absolute shift is a period. If \(u<v\) are periods and the interval has at least \(u+v\) sites, \(v-u\) is a period by going up by v then down by u, or down by u then up by v near the right end. Iterate the Euclidean algorithm. The interval has length exceeding twice every input period.

The cell center is an integer. At every integer multiple of d on either side of it in the inner interval h takes the same value as at its reflection. Thus
\[
                        T/d=O_C(DJ^2+A),
\]
using the failed reflections and the at most \(2A\) changes. There are at least a constant times \(T/d\) such arguments by the size of T. Therefore
\[
           k=O_C(1+A+nDJ^2/T)=O_C(1+DJ\sqrt{n/P}).
\]
This proves (2), with only the three guard comparisons through the actual menus. No multiple independent copies of a single menu were used.

## 5. The upper price band

The lower half \(b_i\le3P/2\) costs \(O(D)\) by [the distant witness](remote_trimming.md#3-the-lower-part). Split the other positions into a bounded number of ranges of diameter at most \(P/16\). Write \(h_i=2P-b_i\) and choose a site j of minimum h. Near j at distance at most \(2\max(h_j,D)\) the count is \(O(D)\) by [the upper part of the same argument](remote_trimming.md#4-the-upper-part). At greater distance v from j shorten the nominal height to
\[
                           \min(b_i,2P+h_j-v-1).
\]
The new suffix loss is at most \(2D\), and the interval hypothesis is unchanged on the restricted menu. At distances \(s\le v<2s\) on either side split into two ranges of diameter \(\le s/2\). On each, the shortened heights lie between \(3P/2\) and \(2P-1-s/2\). Use (2) on those ranges with \(n=s/2\), rounding the diameter down and using the same proof for the constant multiple in the suffix loss. For the few scales \(s=O(D)\) use spacing, and for the bounded number of largest scales where \(n>P/32\) use ordinary interior reflection.

The terms one cost \(O(J)\). The terms \(O(D)\) at \(s\gtrsim P/J^2\) cost \(O(D\log(2+J))\) and the rest sum geometrically to \(O(D)\). This proves (1). If \(P=O(D)\) spacing alone covers all the assertions where it is needed.

The [finite tests](check_reflections.py) and [receipt](check_reflections.txt) check the pointwise guard inclusions, dyadic reflection recursion on all 16-bit words, sparse errors in periodic words of larger size, and the geometric sum. These controls address the numerical argument only. The application to actual physical prices and order appears in [upper forks](upper_forks.md).
